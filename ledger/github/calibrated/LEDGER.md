# Ledger de picks — proyección calibrada (workflow de GitHub)
_Actualizado: 2026-12-23 18:54 UTC · un pick por partido y mercado (primer snapshot del modelo, con la línea de DraftKings del NBA Odds Tracker (o de ESPN si el partido no está en el tracker) en ese momento)._

Generado por el workflow *Ejecutar modelo* con la proyección calibrada hacia el mercado, la misma de las tablas de la corrida. Incluye todos los partidos, no sólo los picks recomendados. Proyección cruda: [../LEDGER.md](../LEDGER.md)

**Mercado vs modelo:** ▲ *a favor* = la línea de cierre se movió hacia el número del modelo (CLV positivo); ▼ *en contra* = se alejó; umbral 0.25 pts en spread/total y 0.5 pp de probabilidad en ML. CLV en puntos (spread/total) o en pp de probabilidad sin vig (ML). Spread y total se califican contra la línea del pick a −110; ML al precio del pick.

## Récord

| Grupo | Valor | Picks | Calificados | Récord | WR | Unidades | ROI | CLV medio |
|---|---|---|---|---|---|---|---|---|
| GENERAL | todos | 9 | 9 | 2-7-0 | 22.2% | -5.22 | -58.0% | -2.317 |
| mercado | ml | 3 | 3 | 0-3-0 | 0.0% | -3.00 | -100.0% | -0.108 |
| mercado | spread | 3 | 3 | 0-3-0 | 0.0% | -3.00 | -100.0% | -5.000 |
| mercado | total | 3 | 3 | 2-1-0 | 66.7% | +0.78 | +26.0% | -2.000 |
| movimiento | en contra | 5 | 5 | 1-4-0 | 20.0% | -3.09 | -61.8% | -3.243 |
| movimiento | pendiente | 2 | 2 | 0-2-0 | 0.0% | -2.00 | -100.0% | — |
| movimiento | sin movimiento | 2 | 2 | 1-1-0 | 50.0% | -0.13 | -6.5% | +0.000 |
| mercado × movimiento | ml · en contra | 2 | 2 | 0-2-0 | 0.0% | -2.00 | -100.0% | -0.108 |
| mercado × movimiento | ml · pendiente | 1 | 1 | 0-1-0 | 0.0% | -1.00 | -100.0% | — |
| mercado × movimiento | spread · en contra | 2 | 2 | 0-2-0 | 0.0% | -2.00 | -100.0% | -5.000 |
| mercado × movimiento | spread · pendiente | 1 | 1 | 0-1-0 | 0.0% | -1.00 | -100.0% | — |
| mercado × movimiento | total · en contra | 1 | 1 | 1-0-0 | 100.0% | +0.91 | +90.9% | -6.000 |
| mercado × movimiento | total · sin movimiento | 2 | 2 | 1-1-0 | 50.0% | -0.13 | -6.5% | +0.000 |

## CLV y movimiento del mercado hacia el modelo

_% hacia el modelo = picks en que la línea se movió a favor ÷ picks con movimiento (sin contar "sin movimiento"); 50% es lo esperado por azar y `p (azar)` es la probabilidad de ver ese % o más si la línea se moviera al azar. CLV medio por pick con cierre conocido, con su intervalo de confianza del 95%: si el intervalo no incluye 0, el CLV es distinguible del azar._

| Mercado | Con cierre | ▲ a favor | ▼ en contra | % hacia el modelo | p (azar) | CLV medio | IC 95% |
|---|---|---|---|---|---|---|---|
| Spread | 2 | 0 | 2 | 0.0% | 1.000 | -5.00 pts | [-8.92, -1.08] |
| Total | 3 | 0 | 1 | 0.0% | 1.000 | -2.00 pts | [-5.92, +1.92] |
| ML | 2 | 0 | 2 | 0.0% | 1.000 | -10.81 pp | [-21.71, +0.09] |
| **Todos** | 7 | 0 | 5 | 0.0% | 1.000 | — | — |

## Picks

| Fecha | Partido | Mercado | Pick | Línea pick | Cierre | Mercado vs modelo | CLV | Alertas | % público en pick | Resultado | Unidades |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-22 | DAL @ GS | ML | GS ML | 58.3% | 41.9% | ▼ en contra | -16.37 | RLM | 54 | ❌ L | -1.00 |
| 2026-12-22 | DAL @ GS | Spread | GS -3.5 | -3.5 | +3.5 | ▼ en contra | -7.00 | OFF_MARKET,RLM | 54 | ❌ L | -1.00 |
| 2026-12-22 | DAL @ GS | Total | Over 227.5 | 227.5 | 221.5 | ▼ en contra | -6.00 | RLM | 72 | ✅ W | +0.91 |
| 2026-12-22 | DET @ OKC | ML | OKC ML | 52.7% | 47.5% | ▼ en contra | -5.25 | RLM | 72 | ❌ L | -1.00 |
| 2026-12-22 | DET @ OKC | Spread | OKC -1.5 | -1.5 | +1.5 | ▼ en contra | -3.00 | OFF_MARKET,RLM | 69 | ❌ L | -1.00 |
| 2026-12-22 | DET @ OKC | Total | Over 218.5 | 218.5 | 218.5 | = sin mov. | +0.00 | — | 78 | ✅ W | +0.87 |
| 2026-12-22 | TOR @ WSH | ML | TOR ML | 48.2% | — | … pendiente | — | — | 49 | ❌ L | -1.00 |
| 2026-12-22 | TOR @ WSH | Spread | TOR +1.5 | +1.5 | — | … pendiente | — | — | 39 | ❌ L | -1.00 |
| 2026-12-22 | TOR @ WSH | Total | Over 221.5 | 221.5 | 221.5 | = sin mov. | +0.00 | — | 71 | ❌ L | -1.00 |
