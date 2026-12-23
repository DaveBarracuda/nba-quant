# Ledger de picks — proyección calibrada (workflow de GitHub)
_Actualizado: 2026-12-23 22:32 UTC · un pick por partido y mercado (primer snapshot del modelo, con la línea de DraftKings del NBA Odds Tracker (o de ESPN si el partido no está en el tracker) en ese momento)._

Generado por el workflow *Ejecutar modelo* con la proyección calibrada hacia el mercado, la misma de las tablas de la corrida. Incluye todos los partidos, no sólo los picks recomendados. Proyección cruda: [../LEDGER.md](../LEDGER.md)

**Mercado vs modelo:** ▲ *a favor* = la línea de cierre se movió hacia el número del modelo (CLV positivo); ▼ *en contra* = se alejó; umbral 0.25 pts en spread/total y 0.5 pp de probabilidad en ML. CLV en puntos (spread/total) o en pp de probabilidad sin vig (ML). Spread y total se califican contra la línea del pick a −110; ML al precio del pick.

## Récord

| Grupo | Valor | Picks | Calificados | Récord | WR | Unidades | ROI | CLV medio |
|---|---|---|---|---|---|---|---|---|
| GENERAL | todos | 54 | 9 | 2-7-0 | 22.2% | -5.22 | -58.0% | -2.317 |
| mercado | ml | 18 | 3 | 0-3-0 | 0.0% | -3.00 | -100.0% | -0.108 |
| mercado | spread | 18 | 3 | 0-3-0 | 0.0% | -3.00 | -100.0% | -5.000 |
| mercado | total | 18 | 3 | 2-1-0 | 66.7% | +0.78 | +26.0% | -2.000 |
| movimiento | en contra | 5 | 5 | 1-4-0 | 20.0% | -3.09 | -61.8% | -3.243 |
| movimiento | pendiente | 47 | 2 | 0-2-0 | 0.0% | -2.00 | -100.0% | — |
| movimiento | sin movimiento | 2 | 2 | 1-1-0 | 50.0% | -0.13 | -6.5% | +0.000 |
| mercado × movimiento | ml · en contra | 2 | 2 | 0-2-0 | 0.0% | -2.00 | -100.0% | -0.108 |
| mercado × movimiento | ml · pendiente | 16 | 1 | 0-1-0 | 0.0% | -1.00 | -100.0% | — |
| mercado × movimiento | spread · en contra | 2 | 2 | 0-2-0 | 0.0% | -2.00 | -100.0% | -5.000 |
| mercado × movimiento | spread · pendiente | 16 | 1 | 0-1-0 | 0.0% | -1.00 | -100.0% | — |
| mercado × movimiento | total · en contra | 1 | 1 | 1-0-0 | 100.0% | +0.91 | +90.9% | -6.000 |
| mercado × movimiento | total · pendiente | 15 | 0 | 0-0-0 | — | +0.00 | — | — |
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
| 2026-12-23 | GS @ LAC | ML | LAC ML | 39.0% | — | … pendiente | — | — | 13 | pendiente | — |
| 2026-12-23 | GS @ LAC | Spread | LAC +4.5 | +4.5 | — | … pendiente | — | — | 48 | pendiente | — |
| 2026-12-23 | GS @ LAC | Total | Under 229.5 | 229.5 | — | … pendiente | — | — | 39 | pendiente | — |
| 2026-12-23 | DAL @ SAC | ML | SAC ML | 28.1% | — | … pendiente | — | — | 4 | pendiente | — |
| 2026-12-23 | DAL @ SAC | Spread | DAL -7.5 | -7.5 | — | … pendiente | — | — | 72 | pendiente | — |
| 2026-12-23 | DAL @ SAC | Total | Under 228.5 | 228.5 | — | … pendiente | — | — | 30 | pendiente | — |
| 2026-12-23 | DEN @ LAL | ML | DEN ML | 40.1% | — | … pendiente | — | — | 11 | pendiente | — |
| 2026-12-23 | DEN @ LAL | Spread | DEN +3.5 | +3.5 | — | … pendiente | — | — | 36 | pendiente | — |
| 2026-12-23 | DEN @ LAL | Total | Under 234.5 | 234.5 | — | … pendiente | — | — | 33 | pendiente | — |
| 2026-12-23 | IND @ PHX | ML | IND ML | 44.9% | — | … pendiente | — | — | 22 | pendiente | — |
| 2026-12-23 | IND @ PHX | Spread | IND +2.5 | +2.5 | — | … pendiente | — | — | 44 | pendiente | — |
| 2026-12-23 | IND @ PHX | Total | Under 223.5 | 223.5 | — | … pendiente | — | — | 24 | pendiente | — |
| 2026-12-23 | MIN @ MIL | ML | MIL ML | 20.9% | — | … pendiente | — | — | 3 | pendiente | — |
| 2026-12-23 | MIN @ MIL | Spread | MIL +11.5 | +11.5 | — | … pendiente | — | — | 32 | pendiente | — |
| 2026-12-23 | MIN @ MIL | Total | Over 226.5 | 226.5 | — | … pendiente | — | — | 64 | pendiente | — |
| 2026-12-23 | OKC @ NO | ML | OKC ML | 54.9% | — | … pendiente | — | — | 71 | pendiente | — |
| 2026-12-23 | OKC @ NO | Spread | OKC -2.5 | -2.5 | — | … pendiente | — | — | 64 | pendiente | — |
| 2026-12-23 | OKC @ NO | Total | Over 226.5 | 226.5 | — | … pendiente | — | — | 66 | pendiente | — |
| 2026-12-23 | TOR @ MEM | ML | TOR ML | 31.3% | — | … pendiente | — | — | 11 | pendiente | — |
| 2026-12-23 | TOR @ MEM | Spread | TOR +6.5 | +6.5 | — | … pendiente | — | — | 47 | pendiente | — |
| 2026-12-23 | TOR @ MEM | Total | Under 218.5 | 218.5 | — | … pendiente | — | — | 19 | pendiente | — |
| 2026-12-23 | CHI @ MIA | ML | CHI ML | 25.5% | — | … pendiente | — | — | 6 | pendiente | — |
| 2026-12-23 | CHI @ MIA | Spread | MIA -8.5 | -8.5 | — | … pendiente | — | — | 54 | pendiente | — |
| 2026-12-23 | CHI @ MIA | Total | Under 236.5 | 236.5 | — | … pendiente | — | — | 44 | pendiente | — |
| 2026-12-23 | HOU @ PHI | ML | PHI ML | 34.2% | — | … pendiente | — | — | 20 | pendiente | — |
| 2026-12-23 | HOU @ PHI | Spread | PHI +5.5 | +5.5 | — | … pendiente | — | — | 43 | pendiente | — |
| 2026-12-23 | HOU @ PHI | Total | Under 224.5 | 224.5 | — | … pendiente | — | — | 30 | pendiente | — |
| 2026-12-23 | POR @ BOS | ML | POR ML | 21.0% | — | … pendiente | — | — | 5 | pendiente | — |
| 2026-12-23 | POR @ BOS | Spread | POR +10.5 | +10.5 | — | … pendiente | — | — | 42 | pendiente | — |
| 2026-12-23 | POR @ BOS | Total | Over 215.5 | 215.5 | — | … pendiente | — | — | 86 | pendiente | — |
| 2026-12-23 | SA @ BKN | ML | BKN ML | 19.5% | — | … pendiente | — | — | 5 | pendiente | — |
| 2026-12-23 | SA @ BKN | Spread | BKN +11.5 | +11.5 | — | … pendiente | — | — | 43 | pendiente | — |
| 2026-12-23 | SA @ BKN | Total | Under 215.5 | 215.5 | — | … pendiente | — | — | 14 | pendiente | — |
| 2026-12-23 | UTAH @ NY | ML | UTAH ML | 32.0% | — | … pendiente | — | — | 6 | pendiente | — |
| 2026-12-23 | UTAH @ NY | Spread | NY -6.5 | -6.5 | — | … pendiente | — | — | 46 | pendiente | — |
| 2026-12-23 | UTAH @ NY | Total | Over 224.5 | 224.5 | — | … pendiente | — | — | 68 | pendiente | — |
| 2026-12-23 | CHA @ ORL | ML | CHA ML | 40.0% | — | … pendiente | — | — | 21 | pendiente | — |
| 2026-12-23 | CHA @ ORL | Spread | CHA +3.5 | +3.5 | — | … pendiente | — | — | 45 | pendiente | — |
| 2026-12-23 | CHA @ ORL | Total | Under 208.5 | 208.5 | — | … pendiente | — | — | 18 | pendiente | — |
| 2026-12-23 | CLE @ WSH | ML | WSH ML | 26.0% | — | … pendiente | — | — | 12 | pendiente | — |
| 2026-12-23 | CLE @ WSH | Spread | CLE -8.5 | -8.5 | — | … pendiente | — | — | 37 | pendiente | — |
| 2026-12-23 | CLE @ WSH | Total | Over 225.5 | 225.5 | — | … pendiente | — | — | 65 | pendiente | — |
| 2026-12-23 | DET @ ATL | ML | ATL ML | 54.8% | — | … pendiente | — | — | 66 | pendiente | — |
| 2026-12-23 | DET @ ATL | Spread | ATL -2.5 | -2.5 | — | … pendiente | — | — | 47 | pendiente | — |
| 2026-12-23 | DET @ ATL | Total | Over 219.5 | 219.5 | — | … pendiente | — | — | 77 | pendiente | — |
| 2026-12-22 | DAL @ GS | ML | GS ML | 58.3% | 41.9% | ▼ en contra | -16.37 | RLM | 54 | ❌ L | -1.00 |
| 2026-12-22 | DAL @ GS | Spread | GS -3.5 | -3.5 | +3.5 | ▼ en contra | -7.00 | OFF_MARKET,RLM | 54 | ❌ L | -1.00 |
| 2026-12-22 | DAL @ GS | Total | Over 227.5 | 227.5 | 221.5 | ▼ en contra | -6.00 | RLM | 72 | ✅ W | +0.91 |
| 2026-12-22 | DET @ OKC | ML | OKC ML | 52.7% | 47.5% | ▼ en contra | -5.25 | RLM | 72 | ❌ L | -1.00 |
| 2026-12-22 | DET @ OKC | Spread | OKC -1.5 | -1.5 | +1.5 | ▼ en contra | -3.00 | OFF_MARKET,RLM | 69 | ❌ L | -1.00 |
| 2026-12-22 | DET @ OKC | Total | Over 218.5 | 218.5 | 218.5 | = sin mov. | +0.00 | — | 78 | ✅ W | +0.87 |
| 2026-12-22 | TOR @ WSH | ML | TOR ML | 48.2% | — | … pendiente | — | — | 49 | ❌ L | -1.00 |
| 2026-12-22 | TOR @ WSH | Spread | TOR +1.5 | +1.5 | — | … pendiente | — | — | 39 | ❌ L | -1.00 |
| 2026-12-22 | TOR @ WSH | Total | Over 221.5 | 221.5 | 221.5 | = sin mov. | +0.00 | — | 71 | ❌ L | -1.00 |
