# Calibración de puntos por equipo hacia el mercado

Implementación: `src/nba_quant/simulation/market_calibration.py` (`TeamPointsCalibrator`),
activada por defecto en `simulate` (`--no-market-calibration` la apaga).

## Objetivo

Minimizar el error entre los puntos proyectados por el modelo para cada equipo y los que implica
la línea de cierre:

    local     = (total − spread_local) / 2
    visitante = (total + spread_local) / 2

## Modelo elegido: mezcla 90/10 de dos componentes

Para cada fecha, con filas equipo-partido estrictamente anteriores (ventana de 60 días):

**A. Corrección del modelo** (vida media 5 d, λ 0.01, Huber δ 1.5):

    mercado − modelo = c + h·local + β_f·(pf − 112) + β_a·(pa − 112)
                       + b·b2b + b'·b2b_rival + o[equipo] + d[rival]

**B. Ratings de mercado sin modelo** (vida media 1 d, λ 0.01, mínimos cuadrados):

    mercado = c + h·local + b·b2b + b'·b2b_rival + o[equipo] + d[rival]

**Proyección = 0.9·A + 0.1·B** (B sólo si ambos equipos tienen rating; tope ±12 pts).

- `pf`, `pa`: puntos del modelo a favor y en contra.
- `b2b`: el equipo jugó el día anterior.
- `o`, `d`: ataque y defensa de cada equipo.

A aporta lo que el modelo sabe (ritmo, eficiencia, bajas); B aporta lo que el mercado ha dicho
en los últimos días y el modelo todavía no recoge.

## Protocolo

Backtest base point-in-time (`backtest --seasons 2026 2027 --min-games 5`): 1,552 partidos con
cuota. Walk-forward: cada fecha se ajusta sólo con partidos anteriores.

- **Tuning** (toda selección: familia, hiperparámetros, peso de mezcla): 2025-12-15 → 2026-06-30,
  930 partidos.
- **Holdout** (sólo se mide, nunca se usa para elegir): 2026-27, 317 partidos.

## Búsqueda: MAE de puntos por equipo en tuning

| Familia / variante | Mejor configuración | Tuning |
|---|---|---|
| Sin calibrar | — | 2.852 |
| Sesgo global + local | vida media 30 d | 2.864 |
| Lineal global (pf, pa) | 30 d | 2.802 |
| A: + ataque/defensa por equipo | 5 d, λ 0.03 | 1.799 |
| A: + ventaja local por equipo / descanso ≥ 3 | no mejoran | — |
| A: + back-to-back | 4 d, λ 0.01 | 1.712 |
| A: + back-to-back + Huber | 5 d, λ 0.01, δ 1.5 | 1.684 |
| B: ratings de mercado puros | 3 d, λ 0.01 | 1.811 |
| C: GBM (HistGradientBoosting) sobre el residuo de A | prof. 2, lr 0.03 | 1.691 |
| **D: mezcla A/B** | **w_A 0.9, B con vida media 1 d** | **1.677** |

Más de 300 combinaciones en total. Cerca del óptimo la superficie es plana:
- **A:** las vidas medias de 4 y 6 d y los umbrales Huber de 1.0 y 2.0 dan peor resultado; λ da casi lo mismo entre 0.001 y 0.01.
- **D:** las combinaciones de w_A 0.85–0.95 con vida media de B de 1–3 d quedan todas a menos de 0.004 del mejor.
- **C:** el GBM no mejora a A en tuning. Las no linealidades restantes que puede aprender son ruido.

## Resultado fuera de muestra: 2026-27 (317 partidos)

| Familia (config de tuning) | Pts equipo | Margen | Total |
|---|---|---|---|
| Sin calibrar | 2.62 | 2.97 | 4.36 |
| B ratings de mercado | 2.09 | 2.48 | 3.33 |
| A corrección del modelo | 1.73 | 2.07 | 2.87 |
| C GBM sobre A | 1.73 | 2.06 | 2.83 |
| **D mezcla (elegida)** | **1.71** | **2.05** | **2.83** |

El orden fuera de muestra coincide con el del tuning. Resultado: −35% en puntos por equipo, −31% en margen y −35% en total. Los números son de la clase de producción.

## Hasta dónde se puede bajar

Referencia del piso: la propia línea de apertura del mercado comparada con su cierre.

| Mismo cálculo de error vs cierre | Pts equipo | Margen | Total |
|---|---|---|---|
| Apertura del mercado (tuning, 930) | 1.53 | 1.50 | 2.62 |
| Apertura del mercado (2026-27, 317) | 1.55 | 1.67 | 2.56 |
| Modelo calibrado (2026-27) | 1.71 | 2.05 | 2.83 |

La apertura es la mejor estimación del propio mercado antes de que lleguen lesiones, alineaciones y dinero. Aun así se queda a 1.55 pts por equipo del cierre. El modelo calibrado, sin ver ninguna línea del día, queda a 0.16 pts de ese piso. Para bajar de ahí habría que tomar como dato la apertura del mismo partido, y entonces la proyección copiaría al mercado. Eso inutiliza el método, que se basa en medir si la línea se mueve hacia el modelo.

Comprobación: si a la proyección calibrada se le mezcla la apertura del mismo partido (peso elegido
en tuning: 40% modelo, 60% apertura), el error baja a 1.41 en tuning y a 1.42 en 2026-27. Bajar
del piso es posible, pero sólo metiendo la línea del mercado dentro de la proyección. Con pesos separados para margen y total
(15% y 55% de modelo) el tuning baja a 1.38, pero 2026-27 sube a 1.45: es sobreajuste, así que se
mantiene un peso único. Está disponible con `--calibrate-with-opening`, y por defecto no
está activado: el edge se reduce al 40% y los umbrales de 3 y 8 pts del método dejarían de valer.

Además, lo que queda no se explica con estos datos:
- El GBM, que puede aprender no linealidades e interacciones con descanso, ritmo y puntos proyectados, no mejora.
- Los ratings de mercado puros, que no dependen de errores del modelo, quedan peor.

El residuo de ~1.7 pts viene de información del día que el backtest histórico no tiene: lesiones, alineaciones y traspasos. En producción esas bajas se suman a la proyección, así que el error en vivo debería ser menor.

## Advertencias

- Calibrar hacia el cierre acerca las proyecciones al mercado: las ventajas (edge) del método
  se reducen y saldrán menos picks. Minimiza el error vs mercado; no mejora la capacidad de
  ganarle al cierre.
- Cuesta un backtest base de ~60 días en cada `simulate`.
