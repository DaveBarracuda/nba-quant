# Ledger de picks — proyección calibrada (workflow de GitHub)
_Actualizado: 2026-12-22 20:01 UTC · un pick por partido y mercado (primer snapshot del modelo, con la línea de DraftKings del NBA Odds Tracker (o de ESPN si el partido no está en el tracker) en ese momento)._

Generado por el workflow *Ejecutar modelo* con la proyección calibrada hacia el mercado, la misma de las tablas de la corrida. Incluye todos los partidos, no sólo los picks recomendados. Proyección cruda: [../LEDGER.md](../LEDGER.md)

**Mercado vs modelo:** ▲ *a favor* = la línea de cierre se movió hacia el número del modelo (CLV positivo); ▼ *en contra* = se alejó; umbral 0.25 pts en spread/total y 0.5 pp de probabilidad en ML. CLV en puntos (spread/total) o en pp de probabilidad sin vig (ML). Spread y total se califican contra la línea del pick a −110; ML al precio del pick.

## Récord

| Grupo | Valor | Picks | Calificados | Récord | WR | Unidades | ROI | CLV medio |
|---|---|---|---|---|---|---|---|---|
| GENERAL | todos | 9 | 0 | 0-0-0 | — | +0.00 | — | — |
| mercado | ml | 3 | 0 | 0-0-0 | — | +0.00 | — | — |
| mercado | spread | 3 | 0 | 0-0-0 | — | +0.00 | — | — |
| mercado | total | 3 | 0 | 0-0-0 | — | +0.00 | — | — |
| movimiento | pendiente | 9 | 0 | 0-0-0 | — | +0.00 | — | — |
| mercado × movimiento | ml · pendiente | 3 | 0 | 0-0-0 | — | +0.00 | — | — |
| mercado × movimiento | spread · pendiente | 3 | 0 | 0-0-0 | — | +0.00 | — | — |
| mercado × movimiento | total · pendiente | 3 | 0 | 0-0-0 | — | +0.00 | — | — |

## CLV y movimiento del mercado hacia el modelo

_% hacia el modelo = picks en que la línea se movió a favor ÷ picks con movimiento (sin contar "sin movimiento"); 50% es lo esperado por azar y `p (azar)` es la probabilidad de ver ese % o más si la línea se moviera al azar. CLV medio por pick con cierre conocido, con su intervalo de confianza del 95%: si el intervalo no incluye 0, el CLV es distinguible del azar._

| Mercado | Con cierre | ▲ a favor | ▼ en contra | % hacia el modelo | p (azar) | CLV medio | IC 95% |
|---|---|---|---|---|---|---|---|
| Spread | 0 | 0 | 0 | — | — | — | — |
| Total | 0 | 0 | 0 | — | — | — | — |
| ML | 0 | 0 | 0 | — | — | — | — |
| **Todos** | 0 | 0 | 0 | — | — | — | — |

## Picks

| Fecha | Partido | Mercado | Pick | Línea pick | Cierre | Mercado vs modelo | CLV | Alertas | % público en pick | Resultado | Unidades |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-22 | DAL @ GS | ML | GS ML | 58.3% | — | … pendiente | — | — | 74 | pendiente | — |
| 2026-12-22 | DAL @ GS | Spread | GS -3.5 | -3.5 | — | … pendiente | — | — | 61 | pendiente | — |
| 2026-12-22 | DAL @ GS | Total | Over 227.5 | 227.5 | — | … pendiente | — | — | 60 | pendiente | — |
| 2026-12-22 | DET @ OKC | ML | OKC ML | 52.7% | — | … pendiente | — | — | 69 | pendiente | — |
| 2026-12-22 | DET @ OKC | Spread | OKC -1.5 | -1.5 | — | … pendiente | — | — | 64 | pendiente | — |
| 2026-12-22 | DET @ OKC | Total | Over 218.5 | 218.5 | — | … pendiente | — | — | 82 | pendiente | — |
| 2026-12-22 | TOR @ WSH | ML | TOR ML | 48.2% | — | … pendiente | — | — | 51 | pendiente | — |
| 2026-12-22 | TOR @ WSH | Spread | TOR +1.5 | +1.5 | — | … pendiente | — | — | 40 | pendiente | — |
| 2026-12-22 | TOR @ WSH | Total | Over 221.5 | 221.5 | — | … pendiente | — | — | 74 | pendiente | — |
