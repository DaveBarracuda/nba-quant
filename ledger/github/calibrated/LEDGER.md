# Ledger de picks — proyección calibrada (workflow de GitHub)
_Actualizado: 2026-12-28 17:52 UTC · un pick por partido y mercado (primer snapshot del modelo, con la línea de DraftKings del NBA Odds Tracker (o de ESPN si el partido no está en el tracker) en ese momento)._

Generado por el workflow *Ejecutar modelo* con la proyección calibrada hacia el mercado, la misma de las tablas de la corrida. Incluye todos los partidos, no sólo los picks recomendados. Proyección cruda: [../LEDGER.md](../LEDGER.md)

**Mercado vs modelo:** ▲ *a favor* = la línea de cierre se movió hacia el número del modelo (CLV positivo); ▼ *en contra* = se alejó; umbral 0.25 pts en spread/total y 0.5 pp de probabilidad en ML. CLV en puntos (spread/total) o en pp de probabilidad sin vig (ML). Spread y total se califican contra la línea del pick a −110; ML al precio del pick.

## Récord

| Grupo | Valor | Picks | Calificados | Récord | WR | Unidades | ROI | CLV medio |
|---|---|---|---|---|---|---|---|---|
| GENERAL | todos | 126 | 78 | 42-36-0 | 53.8% | +7.90 | +10.1% | -0.234 |
| mercado | ml | 42 | 26 | 12-14-0 | 46.2% | +2.65 | +10.2% | -0.016 |
| mercado | spread | 42 | 26 | 15-11-0 | 57.7% | +2.57 | +9.9% | -0.900 |
| mercado | total | 42 | 26 | 15-11-0 | 57.7% | +2.67 | +10.3% | +0.071 |
| movimiento | a favor | 14 | 14 | 8-6-0 | 57.1% | +1.34 | +9.5% | +1.005 |
| movimiento | en contra | 12 | 12 | 4-8-0 | 33.3% | -3.83 | -31.9% | -1.855 |
| movimiento | pendiente | 91 | 43 | 23-20-0 | 53.5% | +5.75 | +13.4% | — |
| movimiento | sin movimiento | 9 | 9 | 7-2-0 | 77.8% | +4.64 | +51.6% | +0.000 |
| mercado × movimiento | ml · a favor | 5 | 5 | 2-3-0 | 40.0% | -1.03 | -20.6% | +0.014 |
| mercado × movimiento | ml · en contra | 5 | 5 | 1-4-0 | 20.0% | -2.54 | -50.8% | -0.051 |
| mercado × movimiento | ml · pendiente | 31 | 15 | 8-7-0 | 53.3% | +5.08 | +33.9% | — |
| mercado × movimiento | ml · sin movimiento | 1 | 1 | 1-0-0 | 100.0% | +1.14 | +114.0% | +0.002 |
| mercado × movimiento | spread · a favor | 2 | 2 | 1-1-0 | 50.0% | -0.13 | -6.5% | +1.000 |
| mercado × movimiento | spread · en contra | 3 | 3 | 0-3-0 | 0.0% | -3.00 | -100.0% | -3.667 |
| mercado × movimiento | spread · pendiente | 32 | 16 | 10-6-0 | 62.5% | +3.00 | +18.8% | — |
| mercado × movimiento | spread · sin movimiento | 5 | 5 | 4-1-0 | 80.0% | +2.70 | +54.0% | +0.000 |
| mercado × movimiento | total · a favor | 7 | 7 | 5-2-0 | 71.4% | +2.50 | +35.7% | +1.714 |
| mercado × movimiento | total · en contra | 4 | 4 | 3-1-0 | 75.0% | +1.71 | +42.8% | -2.750 |
| mercado × movimiento | total · pendiente | 28 | 12 | 5-7-0 | 41.7% | -2.34 | -19.5% | — |
| mercado × movimiento | total · sin movimiento | 3 | 3 | 2-1-0 | 66.7% | +0.80 | +26.8% | +0.000 |

## CLV y movimiento del mercado hacia el modelo

_% hacia el modelo = picks en que la línea se movió a favor ÷ picks con movimiento (sin contar "sin movimiento"); 50% es lo esperado por azar y `p (azar)` es la probabilidad de ver ese % o más si la línea se moviera al azar. CLV medio por pick con cierre conocido, con su intervalo de confianza del 95%: si el intervalo no incluye 0, el CLV es distinguible del azar._

| Mercado | Con cierre | ▲ a favor | ▼ en contra | % hacia el modelo | p (azar) | CLV medio | IC 95% |
|---|---|---|---|---|---|---|---|
| Spread | 10 | 2 | 3 | 40.0% | 0.812 | -0.90 pts | [-2.40, +0.60] |
| Total | 14 | 7 | 4 | 63.6% | 0.274 | +0.07 pts | [-1.15, +1.30] |
| ML | 11 | 5 | 5 | 50.0% | 0.623 | -1.64 pp | [-4.79, +1.50] |
| **Todos** | 35 | 14 | 12 | 53.8% | 0.423 | — | — |

## Picks

| Fecha | Partido | Mercado | Pick | Línea pick | Cierre | Mercado vs modelo | CLV | Alertas | % público en pick | Resultado | Unidades |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-28 | MIN @ DEN | ML | DEN ML | 63.5% | — | … pendiente | — | — | 82 | pendiente | — |
| 2026-12-28 | MIN @ DEN | Spread | DEN -4.5 | -4.5 | — | … pendiente | — | — | 65 | pendiente | — |
| 2026-12-28 | MIN @ DEN | Total | Under 229.5 | 229.5 | — | … pendiente | — | — | 43 | pendiente | — |
| 2026-12-28 | GS @ PHX | ML | GS ML | 23.2% | — | … pendiente | — | — | 29 | pendiente | — |
| 2026-12-28 | GS @ PHX | Spread | GS +9.5 | +9.5 | — | … pendiente | — | — | 63 | pendiente | — |
| 2026-12-28 | GS @ PHX | Total | Over 218.5 | 218.5 | — | … pendiente | — | — | 71 | pendiente | — |
| 2026-12-28 | CLE @ BOS | ML | CLE ML | 23.4% | — | … pendiente | — | — | 12 | pendiente | — |
| 2026-12-28 | CLE @ BOS | Spread | CLE +10.5 | +10.5 | — | … pendiente | — | — | 51 | pendiente | — |
| 2026-12-28 | CLE @ BOS | Total | Over 222.5 | 222.5 | — | … pendiente | — | — | 67 | pendiente | — |
| 2026-12-28 | NO @ TOR | ML | NO ML | 37.7% | — | … pendiente | — | — | 14 | pendiente | — |
| 2026-12-28 | NO @ TOR | Spread | NO +4.5 | +4.5 | — | … pendiente | — | — | 50 | pendiente | — |
| 2026-12-28 | NO @ TOR | Total | Under 223.5 | 223.5 | — | … pendiente | — | — | 40 | pendiente | — |
| 2026-12-27 | MEM @ LAL | ML | LAL ML | 54.5% | — | … pendiente | — | — | 78 | pendiente | — |
| 2026-12-27 | MEM @ LAL | Spread | LAL -2.5 | -2.5 | — | … pendiente | — | — | 45 | pendiente | — |
| 2026-12-27 | MEM @ LAL | Total | Over 221.5 | 221.5 | — | … pendiente | — | — | 75 | pendiente | — |
| 2026-12-27 | PHI @ LAC | ML | LAC ML | 23.4% | — | … pendiente | — | — | 4 | pendiente | — |
| 2026-12-27 | PHI @ LAC | Spread | PHI -9.5 | -9.5 | — | … pendiente | — | — | 74 | pendiente | — |
| 2026-12-27 | PHI @ LAC | Total | Over 220.5 | 220.5 | — | … pendiente | — | — | 80 | pendiente | — |
| 2026-12-27 | MIN @ GS | ML | GS ML | 47.9% | — | … pendiente | — | — | 43 | pendiente | — |
| 2026-12-27 | MIN @ GS | Spread | GS +1.5 | +1.5 | — | … pendiente | — | — | 56 | pendiente | — |
| 2026-12-27 | MIN @ GS | Total | Under 228.5 | 228.5 | — | … pendiente | — | — | 30 | pendiente | — |
| 2026-12-27 | IND @ DEN | ML | IND ML | 21.7% | — | … pendiente | — | — | 9 | pendiente | — |
| 2026-12-27 | IND @ DEN | Spread | IND +10.5 | +10.5 | — | … pendiente | — | — | 55 | pendiente | — |
| 2026-12-27 | IND @ DEN | Total | Over 232.5 | 232.5 | — | … pendiente | — | — | 54 | pendiente | — |
| 2026-12-27 | ATL @ SA | ML | ATL ML | 33.3% | — | … pendiente | — | — | 7 | pendiente | — |
| 2026-12-27 | ATL @ SA | Spread | SA -5.5 | -5.5 | — | … pendiente | — | — | 62 | pendiente | — |
| 2026-12-27 | ATL @ SA | Total | Under 221.5 | 221.5 | — | … pendiente | — | — | 27 | pendiente | — |
| 2026-12-27 | POR @ DET | ML | POR ML | 45.1% | — | … pendiente | — | — | 29 | pendiente | — |
| 2026-12-27 | POR @ DET | Spread | POR +2.5 | +2.5 | — | … pendiente | — | — | 39 | pendiente | — |
| 2026-12-27 | POR @ DET | Total | Over 218.5 | 218.5 | — | … pendiente | — | — | 75 | pendiente | — |
| 2026-12-27 | BKN @ NY | ML | BKN ML | 19.4% | — | … pendiente | — | — | 10 | pendiente | — |
| 2026-12-27 | BKN @ NY | Spread | BKN +11.5 | +11.5 | — | … pendiente | — | — | 62 | pendiente | — |
| 2026-12-27 | BKN @ NY | Total | Under 212.5 | 212.5 | — | … pendiente | — | — | 24 | pendiente | — |
| 2026-12-27 | CHA @ MIA | ML | CHA ML | 23.4% | — | … pendiente | — | — | 10 | pendiente | — |
| 2026-12-27 | CHA @ MIA | Spread | CHA +9.5 | +9.5 | — | … pendiente | — | — | 55 | pendiente | — |
| 2026-12-27 | CHA @ MIA | Total | Over 218.5 | 218.5 | — | … pendiente | — | — | 76 | pendiente | — |
| 2026-12-27 | MIL @ ORL | ML | MIL ML | 26.9% | — | … pendiente | — | — | 6 | pendiente | — |
| 2026-12-27 | MIL @ ORL | Spread | MIL +8.5 | +8.5 | — | … pendiente | — | — | 24 | pendiente | — |
| 2026-12-27 | MIL @ ORL | Total | Under 220.5 | 220.5 | — | … pendiente | — | — | 33 | pendiente | — |
| 2026-12-27 | UTAH @ SAC | ML | SAC ML | 43.7% | — | … pendiente | — | — | 23 | pendiente | — |
| 2026-12-27 | UTAH @ SAC | Spread | SAC +2.5 | +2.5 | — | … pendiente | — | — | 20 | pendiente | — |
| 2026-12-27 | UTAH @ SAC | Total | Under 236.5 | 236.5 | — | … pendiente | — | — | 57 | pendiente | — |
| 2026-12-27 | WSH @ CLE | ML | WSH ML | 20.1% | — | … pendiente | — | — | 11 | pendiente | — |
| 2026-12-27 | WSH @ CLE | Spread | CLE -11.5 | -11.5 | — | … pendiente | — | — | 38 | pendiente | — |
| 2026-12-27 | WSH @ CLE | Total | Under 228.5 | 228.5 | — | … pendiente | — | — | 36 | pendiente | — |
| 2026-12-27 | OKC @ HOU | ML | OKC ML | 10.8% | — | … pendiente | — | — | 14 | pendiente | — |
| 2026-12-27 | OKC @ HOU | Spread | OKC +17.5 | +17.5 | — | … pendiente | — | — | 54 | pendiente | — |
| 2026-12-27 | OKC @ HOU | Total | Over 219.5 | 219.5 | — | … pendiente | — | — | 78 | pendiente | — |
| 2026-12-26 | MEM @ LAC | ML | LAC ML | 24.9% | 23.4% | ▼ en contra | -1.51 | — | 10 | ❌ L | -1.00 |
| 2026-12-26 | MEM @ LAC | Spread | LAC +8.5 | +8.5 | +9.5 | ▼ en contra | -1.00 | — | 44 | ❌ L | -1.00 |
| 2026-12-26 | MEM @ LAC | Total | Over 219.5 | 219.5 | 222.5 | ▲ a favor | +3.00 | — | 64 | ✅ W | +0.93 |
| 2026-12-26 | DET @ CHI | ML | DET ML | 60.9% | 63.2% | ▲ a favor | +2.26 | GRADUAL | 71 | ✅ W | +0.58 |
| 2026-12-26 | DET @ CHI | Spread | DET -4.5 | -4.5 | -4.5 | = sin mov. | -0.00 | — | 46 | ✅ W | +0.97 |
| 2026-12-26 | DET @ CHI | Total | Under 224.5 | 224.5 | 225.5 | ▼ en contra | -1.00 | RLM | 35 | ✅ W | +0.89 |
| 2026-12-26 | PHX @ DAL | ML | PHX ML | 41.6% | 43.0% | ▲ a favor | +1.44 | RLM | 19 | ❌ L | -1.00 |
| 2026-12-26 | PHX @ DAL | Spread | PHX +3.5 | +3.5 | +2.5 | ▲ a favor | +1.00 | RLM | 26 | ❌ L | -1.00 |
| 2026-12-26 | PHX @ DAL | Total | Under 221.5 | 221.5 | 220.5 | ▲ a favor | +1.00 | RLM | 27 | ❌ L | -1.00 |
| 2026-12-26 | TOR @ ORL | ML | TOR ML | 40.0% | 38.5% | ▼ en contra | -1.53 | — | 18 | ❌ L | -1.00 |
| 2026-12-26 | TOR @ ORL | Spread | ORL -3.5 | -3.5 | -4.5 | ▲ a favor | +1.00 | OFF_MARKET | 72 | ✅ W | +0.87 |
| 2026-12-26 | TOR @ ORL | Total | Under 216.5 | 216.5 | 215.5 | ▲ a favor | +1.00 | — | 28 | ✅ W | +0.88 |
| 2026-12-26 | NO @ BKN | ML | NO ML | 44.9% | 45.7% | ▲ a favor | +0.87 | RLM | 30 | ❌ L | -1.00 |
| 2026-12-26 | NO @ BKN | Spread | NO +2.5 | +2.5 | — | … pendiente | — | OFF_MARKET | 34 | ❌ L | -1.00 |
| 2026-12-26 | NO @ BKN | Total | Under 225.5 | 225.5 | 223.5 | ▲ a favor | +2.00 | OFF_MARKET | 48 | ✅ W | +0.89 |
| 2026-12-26 | IND @ UTAH | ML | IND ML | 57.3% | — | … pendiente | — | — | 78 | ✅ W | +0.68 |
| 2026-12-26 | IND @ UTAH | Spread | IND -2.5 | -2.5 | — | … pendiente | — | OFF_MARKET | 68 | ✅ W | +0.85 |
| 2026-12-26 | IND @ UTAH | Total | Over 233.5 | 233.5 | 232.5 | ▼ en contra | -1.00 | — | 53 | ❌ L | -1.00 |
| 2026-12-26 | CHA @ ATL | ML | CHA ML | 34.4% | — | … pendiente | — | — | 12 | ✅ W | +1.79 |
| 2026-12-26 | CHA @ ATL | Spread | CHA +5.5 | +5.5 | +5.5 | = sin mov. | -0.00 | — | 36 | ✅ W | +0.94 |
| 2026-12-26 | CHA @ ATL | Total | Over 214.5 | 214.5 | 211.5 | ▼ en contra | -3.00 | RLM | 66 | ✅ W | +0.91 |
| 2026-12-26 | POR @ WSH | ML | WSH ML | 32.5% | — | … pendiente | — | — | 17 | ✅ W | +1.96 |
| 2026-12-26 | POR @ WSH | Spread | WSH +6.5 | +6.5 | — | … pendiente | — | — | 38 | ✅ W | +0.86 |
| 2026-12-26 | POR @ WSH | Total | Under 222.5 | 222.5 | — | … pendiente | — | — | 49 | ❌ L | -1.00 |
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
