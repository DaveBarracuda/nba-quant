# Ledger de picks — proyección calibrada (workflow de GitHub)
_Actualizado: 2026-12-26 17:46 UTC · un pick por partido y mercado (primer snapshot del modelo, con la línea de DraftKings del NBA Odds Tracker (o de ESPN si el partido no está en el tracker) en ese momento)._

Generado por el workflow *Ejecutar modelo* con la proyección calibrada hacia el mercado, la misma de las tablas de la corrida. Incluye todos los partidos, no sólo los picks recomendados. Proyección cruda: [../LEDGER.md](../LEDGER.md)

**Mercado vs modelo:** ▲ *a favor* = la línea de cierre se movió hacia el número del modelo (CLV positivo); ▼ *en contra* = se alejó; umbral 0.25 pts en spread/total y 0.5 pp de probabilidad en ML. CLV en puntos (spread/total) o en pp de probabilidad sin vig (ML). Spread y total se califican contra la línea del pick a −110; ML al precio del pick.

## Récord

| Grupo | Valor | Picks | Calificados | Récord | WR | Unidades | ROI | CLV medio |
|---|---|---|---|---|---|---|---|---|
| GENERAL | todos | 78 | 54 | 28-26-0 | 51.9% | +3.89 | +7.2% | -0.622 |
| mercado | ml | 26 | 18 | 8-10-0 | 44.4% | +1.65 | +9.2% | -0.033 |
| mercado | spread | 26 | 18 | 10-8-0 | 55.6% | +1.08 | +6.0% | -2.000 |
| mercado | total | 26 | 18 | 10-8-0 | 55.6% | +1.16 | +6.5% | -0.143 |
| movimiento | a favor | 5 | 5 | 3-2-0 | 60.0% | +1.18 | +23.7% | +1.005 |
| movimiento | en contra | 6 | 6 | 2-4-0 | 33.3% | -1.63 | -27.2% | -2.704 |
| movimiento | pendiente | 60 | 36 | 18-18-0 | 50.0% | +1.61 | +4.5% | — |
| movimiento | sin movimiento | 7 | 7 | 5-2-0 | 71.4% | +2.73 | +39.0% | +0.000 |
| mercado × movimiento | ml · a favor | 2 | 2 | 1-1-0 | 50.0% | +0.39 | +19.5% | +0.013 |
| mercado × movimiento | ml · en contra | 3 | 3 | 1-2-0 | 33.3% | -0.54 | -18.0% | -0.075 |
| mercado × movimiento | ml · pendiente | 20 | 12 | 5-7-0 | 41.7% | +0.66 | +5.5% | — |
| mercado × movimiento | ml · sin movimiento | 1 | 1 | 1-0-0 | 100.0% | +1.14 | +114.0% | +0.002 |
| mercado × movimiento | spread · en contra | 2 | 2 | 0-2-0 | 0.0% | -2.00 | -100.0% | -5.000 |
| mercado × movimiento | spread · pendiente | 21 | 13 | 8-5-0 | 61.5% | +2.29 | +17.7% | — |
| mercado × movimiento | spread · sin movimiento | 3 | 3 | 2-1-0 | 66.7% | +0.79 | +26.2% | +0.000 |
| mercado × movimiento | total · a favor | 3 | 3 | 2-1-0 | 66.7% | +0.79 | +26.5% | +1.667 |
| mercado × movimiento | total · en contra | 1 | 1 | 1-0-0 | 100.0% | +0.91 | +90.9% | -6.000 |
| mercado × movimiento | total · pendiente | 19 | 11 | 5-6-0 | 45.5% | -1.34 | -12.2% | — |
| mercado × movimiento | total · sin movimiento | 3 | 3 | 2-1-0 | 66.7% | +0.80 | +26.8% | +0.000 |

## CLV y movimiento del mercado hacia el modelo

_% hacia el modelo = picks en que la línea se movió a favor ÷ picks con movimiento (sin contar "sin movimiento"); 50% es lo esperado por azar y `p (azar)` es la probabilidad de ver ese % o más si la línea se moviera al azar. CLV medio por pick con cierre conocido, con su intervalo de confianza del 95%: si el intervalo no incluye 0, el CLV es distinguible del azar._

| Mercado | Con cierre | ▲ a favor | ▼ en contra | % hacia el modelo | p (azar) | CLV medio | IC 95% |
|---|---|---|---|---|---|---|---|
| Spread | 5 | 0 | 2 | 0.0% | 1.000 | -2.00 pts | [-4.70, +0.70] |
| Total | 7 | 3 | 1 | 75.0% | 0.312 | -0.14 pts | [-2.17, +1.88] |
| ML | 6 | 2 | 3 | 40.0% | 0.812 | -3.27 pp | [-8.77, +2.22] |
| **Todos** | 18 | 5 | 6 | 45.5% | 0.726 | — | — |

## Picks

| Fecha | Partido | Mercado | Pick | Línea pick | Cierre | Mercado vs modelo | CLV | Alertas | % público en pick | Resultado | Unidades |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-26 | MEM @ LAC | ML | LAC ML | 24.9% | — | … pendiente | — | — | 11 | pendiente | — |
| 2026-12-26 | MEM @ LAC | Spread | LAC +8.5 | +8.5 | — | … pendiente | — | — | 41 | pendiente | — |
| 2026-12-26 | MEM @ LAC | Total | Over 219.5 | 219.5 | — | … pendiente | — | — | 50 | pendiente | — |
| 2026-12-26 | DET @ CHI | ML | DET ML | 60.9% | — | … pendiente | — | — | 63 | pendiente | — |
| 2026-12-26 | DET @ CHI | Spread | DET -4.5 | -4.5 | — | … pendiente | — | — | 50 | pendiente | — |
| 2026-12-26 | DET @ CHI | Total | Under 224.5 | 224.5 | — | … pendiente | — | — | 45 | pendiente | — |
| 2026-12-26 | PHX @ DAL | ML | PHX ML | 41.6% | — | … pendiente | — | — | 21 | pendiente | — |
| 2026-12-26 | PHX @ DAL | Spread | PHX +3.5 | +3.5 | — | … pendiente | — | — | 24 | pendiente | — |
| 2026-12-26 | PHX @ DAL | Total | Under 221.5 | 221.5 | — | … pendiente | — | — | 35 | pendiente | — |
| 2026-12-26 | TOR @ ORL | ML | TOR ML | 40.0% | — | … pendiente | — | — | 24 | pendiente | — |
| 2026-12-26 | TOR @ ORL | Spread | ORL -3.5 | -3.5 | — | … pendiente | — | — | 75 | pendiente | — |
| 2026-12-26 | TOR @ ORL | Total | Under 216.5 | 216.5 | — | … pendiente | — | — | 45 | pendiente | — |
| 2026-12-26 | NO @ BKN | ML | NO ML | 44.9% | — | … pendiente | — | — | 34 | pendiente | — |
| 2026-12-26 | NO @ BKN | Spread | NO +2.5 | +2.5 | — | … pendiente | — | — | 36 | pendiente | — |
| 2026-12-26 | NO @ BKN | Total | Under 225.5 | 225.5 | — | … pendiente | — | — | 53 | pendiente | — |
| 2026-12-26 | IND @ UTAH | ML | IND ML | 57.3% | — | … pendiente | — | — | 75 | pendiente | — |
| 2026-12-26 | IND @ UTAH | Spread | IND -2.5 | -2.5 | — | … pendiente | — | — | 68 | pendiente | — |
| 2026-12-26 | IND @ UTAH | Total | Over 233.5 | 233.5 | — | … pendiente | — | — | 42 | pendiente | — |
| 2026-12-26 | CHA @ ATL | ML | CHA ML | 34.4% | — | … pendiente | — | — | 14 | pendiente | — |
| 2026-12-26 | CHA @ ATL | Spread | CHA +5.5 | +5.5 | — | … pendiente | — | — | 31 | pendiente | — |
| 2026-12-26 | CHA @ ATL | Total | Over 214.5 | 214.5 | — | … pendiente | — | — | 56 | pendiente | — |
| 2026-12-26 | POR @ WSH | ML | WSH ML | 32.5% | — | … pendiente | — | — | 17 | pendiente | — |
| 2026-12-26 | POR @ WSH | Spread | WSH +6.5 | +6.5 | — | … pendiente | — | — | 38 | pendiente | — |
| 2026-12-26 | POR @ WSH | Total | Under 222.5 | 222.5 | — | … pendiente | — | — | 49 | pendiente | — |
| 2026-12-23 | GS @ LAC | ML | LAC ML | 39.0% | 38.3% | ▼ en contra | -0.77 | — | 11 | ✅ W | +1.46 |
| 2026-12-23 | GS @ LAC | Spread | LAC +4.5 | +4.5 | +4.5 | = sin mov. | +0.00 | — | 54 | ✅ W | +0.88 |
| 2026-12-23 | GS @ LAC | Total | Under 229.5 | 229.5 | 228.5 | ▲ a favor | +1.00 | — | 36 | ✅ W | +0.88 |
| 2026-12-23 | DAL @ SAC | ML | SAC ML | 28.1% | 29.9% | ▲ a favor | +1.82 | — | 4 | ❌ L | -1.00 |
| 2026-12-23 | DAL @ SAC | Spread | DAL -7.5 | -7.5 | -7.5 | = sin mov. | -0.00 | — | 57 | ❌ L | -1.00 |
| 2026-12-23 | DAL @ SAC | Total | Under 228.5 | 228.5 | 226.5 | ▲ a favor | +2.00 | — | 29 | ✅ W | +0.91 |
| 2026-12-23 | DEN @ LAL | ML | DEN ML | 40.1% | 40.9% | ▲ a favor | +0.74 | GRADUAL,RLM | 11 | ✅ W | +1.39 |
| 2026-12-23 | DEN @ LAL | Spread | DEN +3.5 | +3.5 | — | … pendiente | — | — | 45 | ✅ W | +0.92 |
| 2026-12-23 | DEN @ LAL | Total | Under 234.5 | 234.5 | 232.5 | ▲ a favor | +2.00 | — | 29 | ❌ L | -1.00 |
| 2026-12-23 | IND @ PHX | ML | IND ML | 44.9% | 45.1% | = sin mov. | +0.19 | — | 22 | ✅ W | +1.14 |
| 2026-12-23 | IND @ PHX | Spread | IND +2.5 | +2.5 | +2.5 | = sin mov. | -0.00 | — | 51 | ✅ W | +0.90 |
| 2026-12-23 | IND @ PHX | Total | Under 223.5 | 223.5 | 223.5 | = sin mov. | -0.00 | — | 20 | ✅ W | +0.93 |
| 2026-12-23 | MIN @ MIL | ML | MIL ML | 20.9% | — | … pendiente | — | — | 3 | ❌ L | -1.00 |
| 2026-12-23 | MIN @ MIL | Spread | MIL +11.5 | +11.5 | — | … pendiente | — | — | 32 | ✅ W | +0.86 |
| 2026-12-23 | MIN @ MIL | Total | Over 226.5 | 226.5 | — | … pendiente | — | — | 64 | ❌ L | -1.00 |
| 2026-12-23 | OKC @ NO | ML | OKC ML | 54.9% | — | … pendiente | — | — | 71 | ✅ W | +0.75 |
| 2026-12-23 | OKC @ NO | Spread | OKC -2.5 | -2.5 | — | … pendiente | — | — | 64 | ✅ W | +0.96 |
| 2026-12-23 | OKC @ NO | Total | Over 226.5 | 226.5 | — | … pendiente | — | — | 66 | ❌ L | -1.00 |
| 2026-12-23 | TOR @ MEM | ML | TOR ML | 31.3% | — | … pendiente | — | — | 11 | ❌ L | -1.00 |
| 2026-12-23 | TOR @ MEM | Spread | TOR +6.5 | +6.5 | — | … pendiente | — | — | 47 | ❌ L | -1.00 |
| 2026-12-23 | TOR @ MEM | Total | Under 218.5 | 218.5 | — | … pendiente | — | — | 19 | ❌ L | -1.00 |
| 2026-12-23 | CHI @ MIA | ML | CHI ML | 25.5% | — | … pendiente | — | — | 6 | ✅ W | +2.76 |
| 2026-12-23 | CHI @ MIA | Spread | MIA -8.5 | -8.5 | — | … pendiente | — | — | 54 | ❌ L | -1.00 |
| 2026-12-23 | CHI @ MIA | Total | Under 236.5 | 236.5 | — | … pendiente | — | — | 44 | ❌ L | -1.00 |
| 2026-12-23 | HOU @ PHI | ML | PHI ML | 34.2% | — | … pendiente | — | — | 20 | ❌ L | -1.00 |
| 2026-12-23 | HOU @ PHI | Spread | PHI +5.5 | +5.5 | — | … pendiente | — | — | 43 | ❌ L | -1.00 |
| 2026-12-23 | HOU @ PHI | Total | Under 224.5 | 224.5 | — | … pendiente | — | — | 30 | ✅ W | +0.94 |
| 2026-12-23 | POR @ BOS | ML | POR ML | 21.0% | — | … pendiente | — | — | 5 | ❌ L | -1.00 |
| 2026-12-23 | POR @ BOS | Spread | POR +10.5 | +10.5 | — | … pendiente | — | — | 42 | ✅ W | +0.86 |
| 2026-12-23 | POR @ BOS | Total | Over 215.5 | 215.5 | — | … pendiente | — | — | 86 | ❌ L | -1.00 |
| 2026-12-23 | SA @ BKN | ML | BKN ML | 19.5% | — | … pendiente | — | — | 5 | ❌ L | -1.00 |
| 2026-12-23 | SA @ BKN | Spread | BKN +11.5 | +11.5 | — | … pendiente | — | — | 43 | ✅ W | +0.88 |
| 2026-12-23 | SA @ BKN | Total | Under 215.5 | 215.5 | — | … pendiente | — | — | 14 | ✅ W | +0.90 |
| 2026-12-23 | UTAH @ NY | ML | UTAH ML | 32.0% | — | … pendiente | — | — | 6 | ✅ W | +2.00 |
| 2026-12-23 | UTAH @ NY | Spread | NY -6.5 | -6.5 | — | … pendiente | — | — | 46 | ❌ L | -1.00 |
| 2026-12-23 | UTAH @ NY | Total | Over 224.5 | 224.5 | — | … pendiente | — | — | 68 | ✅ W | +0.94 |
| 2026-12-23 | CHA @ ORL | ML | CHA ML | 40.0% | — | … pendiente | — | — | 21 | ✅ W | +1.40 |
| 2026-12-23 | CHA @ ORL | Spread | CHA +3.5 | +3.5 | — | … pendiente | — | — | 45 | ✅ W | +0.96 |
| 2026-12-23 | CHA @ ORL | Total | Under 208.5 | 208.5 | — | … pendiente | — | — | 18 | ❌ L | -1.00 |
| 2026-12-23 | CLE @ WSH | ML | WSH ML | 26.0% | — | … pendiente | — | — | 12 | ❌ L | -1.00 |
| 2026-12-23 | CLE @ WSH | Spread | CLE -8.5 | -8.5 | — | … pendiente | — | — | 37 | ✅ W | +0.89 |
| 2026-12-23 | CLE @ WSH | Total | Over 225.5 | 225.5 | — | … pendiente | — | — | 65 | ✅ W | +0.93 |
| 2026-12-23 | DET @ ATL | ML | ATL ML | 54.8% | — | … pendiente | — | — | 66 | ✅ W | +0.75 |
| 2026-12-23 | DET @ ATL | Spread | ATL -2.5 | -2.5 | — | … pendiente | — | — | 47 | ✅ W | +0.95 |
| 2026-12-23 | DET @ ATL | Total | Over 219.5 | 219.5 | — | … pendiente | — | — | 77 | ✅ W | +0.93 |
| 2026-12-22 | DAL @ GS | ML | GS ML | 58.3% | 41.9% | ▼ en contra | -16.37 | RLM | 54 | ❌ L | -1.00 |
| 2026-12-22 | DAL @ GS | Spread | GS -3.5 | -3.5 | +3.5 | ▼ en contra | -7.00 | OFF_MARKET,RLM | 54 | ❌ L | -1.00 |
| 2026-12-22 | DAL @ GS | Total | Over 227.5 | 227.5 | 221.5 | ▼ en contra | -6.00 | RLM | 72 | ✅ W | +0.91 |
| 2026-12-22 | DET @ OKC | ML | OKC ML | 52.7% | 47.5% | ▼ en contra | -5.25 | RLM | 72 | ❌ L | -1.00 |
| 2026-12-22 | DET @ OKC | Spread | OKC -1.5 | -1.5 | +1.5 | ▼ en contra | -3.00 | OFF_MARKET,RLM | 69 | ❌ L | -1.00 |
| 2026-12-22 | DET @ OKC | Total | Over 218.5 | 218.5 | 218.5 | = sin mov. | +0.00 | — | 78 | ✅ W | +0.87 |
| 2026-12-22 | TOR @ WSH | ML | TOR ML | 48.2% | — | … pendiente | — | — | 49 | ❌ L | -1.00 |
| 2026-12-22 | TOR @ WSH | Spread | TOR +1.5 | +1.5 | — | … pendiente | — | — | 39 | ❌ L | -1.00 |
| 2026-12-22 | TOR @ WSH | Total | Over 221.5 | 221.5 | 221.5 | = sin mov. | +0.00 | — | 71 | ❌ L | -1.00 |
