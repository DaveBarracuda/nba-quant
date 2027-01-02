# Ledger de picks — workflow de GitHub
_Actualizado: 2027-01-02 18:07 UTC · un pick por partido y mercado (primer snapshot del modelo, con la línea de DraftKings del NBA Odds Tracker (o de ESPN si el partido no está en el tracker) en ese momento)._

Generado por el workflow *Ejecutar modelo* (modelo sin mezcla). El cierre y el movimiento a favor / en contra se toman al liquidar de la misma fuente que la línea del pick. Ledger de la PC local: [../LEDGER.md](../LEDGER.md)

**Mercado vs modelo:** ▲ *a favor* = la línea de cierre se movió hacia el número del modelo (CLV positivo); ▼ *en contra* = se alejó; umbral 0.25 pts en spread/total y 0.5 pp de probabilidad en ML. CLV en puntos (spread/total) o en pp de probabilidad sin vig (ML). Spread y total se califican contra la línea del pick a −110; ML al precio del pick.

## Récord

| Grupo | Valor | Picks | Calificados | Récord | WR | Unidades | ROI | CLV medio |
|---|---|---|---|---|---|---|---|---|
| GENERAL | todos | 1191 | 1191 | 558-633-0 | 46.9% | -83.10 | -7.0% | +0.058 |
| mercado | ml | 397 | 397 | 160-237-0 | 40.3% | -49.19 | -12.4% | +0.002 |
| mercado | spread | 397 | 397 | 191-206-0 | 48.1% | -32.43 | -8.2% | +0.106 |
| mercado | total | 397 | 397 | 207-190-0 | 52.1% | -1.47 | -0.4% | +0.064 |
| movimiento | a favor | 354 | 354 | 182-172-0 | 51.4% | +7.13 | +2.0% | +0.996 |
| movimiento | en contra | 298 | 298 | 131-167-0 | 44.0% | -26.53 | -8.9% | -0.986 |
| movimiento | pendiente | 172 | 172 | 81-91-0 | 47.1% | -3.47 | -2.0% | — |
| movimiento | sin movimiento | 367 | 367 | 164-203-0 | 44.7% | -60.22 | -16.4% | +0.000 |
| mercado × movimiento | ml · a favor | 139 | 139 | 60-79-0 | 43.2% | -9.45 | -6.8% | +0.025 |
| mercado × movimiento | ml · en contra | 115 | 115 | 37-78-0 | 32.2% | -23.78 | -20.7% | -0.025 |
| mercado × movimiento | ml · pendiente | 61 | 61 | 32-29-0 | 52.5% | +13.80 | +22.6% | — |
| mercado × movimiento | ml · sin movimiento | 82 | 82 | 31-51-0 | 37.8% | -29.77 | -36.3% | +0.000 |
| mercado × movimiento | spread · a favor | 88 | 88 | 47-41-0 | 53.4% | +0.71 | +0.8% | +1.625 |
| mercado × movimiento | spread · en contra | 74 | 74 | 38-36-0 | 51.4% | -1.19 | -1.6% | -1.446 |
| mercado × movimiento | spread · pendiente | 58 | 58 | 26-32-0 | 44.8% | -8.29 | -14.3% | — |
| mercado × movimiento | spread · sin movimiento | 177 | 177 | 80-97-0 | 45.2% | -23.66 | -13.4% | +0.000 |
| mercado × movimiento | total · a favor | 127 | 127 | 75-52-0 | 59.1% | +15.86 | +12.5% | +1.622 |
| mercado × movimiento | total · en contra | 109 | 109 | 56-53-0 | 51.4% | -1.56 | -1.4% | -1.688 |
| mercado × movimiento | total · pendiente | 53 | 53 | 23-30-0 | 43.4% | -8.98 | -16.9% | — |
| mercado × movimiento | total · sin movimiento | 108 | 108 | 53-55-0 | 49.1% | -6.80 | -6.3% | +0.000 |

## CLV y movimiento del mercado hacia el modelo

_% hacia el modelo = picks en que la línea se movió a favor ÷ picks con movimiento (sin contar "sin movimiento"); 50% es lo esperado por azar y `p (azar)` es la probabilidad de ver ese % o más si la línea se moviera al azar. CLV medio por pick con cierre conocido, con su intervalo de confianza del 95%: si el intervalo no incluye 0, el CLV es distinguible del azar._

| Mercado | Con cierre | ▲ a favor | ▼ en contra | % hacia el modelo | p (azar) | CLV medio | IC 95% |
|---|---|---|---|---|---|---|---|
| Spread | 339 | 88 | 74 | 54.3% | 0.154 | +0.11 pts | [-0.03, +0.25] |
| Total | 344 | 127 | 109 | 53.8% | 0.134 | +0.06 pts | [-0.11, +0.23] |
| ML | 336 | 139 | 115 | 54.7% | 0.074 | +0.18 pp | [-0.15, +0.51] |
| **Todos** | 1019 | 354 | 298 | 54.3% | 0.016 | — | — |

## Picks

| Fecha | Partido | Mercado | Pick | Línea pick | Cierre | Mercado vs modelo | CLV | Alertas | % público en pick | Resultado | Unidades |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2027-01-01 | BOS @ UTAH | ML | BOS ML | 71.9% | 74.0% | ▲ a favor | +2.12 | — | 96 | ✅ W | +0.34 |
| 2027-01-01 | BOS @ UTAH | Spread | BOS -8.5 | -8.5 | -8.5 | = sin mov. | -0.00 | — | 71 | ✅ W | +0.94 |
| 2027-01-01 | BOS @ UTAH | Total | Over 224.5 | 224.5 | 223.5 | ▼ en contra | -1.00 | RLM | 80 | ✅ W | +0.93 |
| 2027-01-01 | DAL @ HOU | ML | DAL ML | 15.8% | 15.2% | ▼ en contra | -0.51 | RLM | 15 | ✅ W | +5.10 |
| 2027-01-01 | DAL @ HOU | Spread | DAL +13.5 | +13.5 | +13.5 | = sin mov. | -0.00 | — | 54 | ✅ W | +0.89 |
| 2027-01-01 | DAL @ HOU | Total | Over 219.5 | 219.5 | — | … pendiente | — | — | 83 | ❌ L | -1.00 |
| 2027-01-01 | PHI @ MIL | ML | MIL ML | 18.8% | — | … pendiente | — | — | 3 | ❌ L | -1.00 |
| 2027-01-01 | PHI @ MIL | Spread | MIL +12.5 | +12.5 | — | … pendiente | — | — | 29 | ✅ W | +0.88 |
| 2027-01-01 | PHI @ MIL | Total | Over 229.5 | 229.5 | — | … pendiente | — | — | 67 | ❌ L | -1.00 |
| 2027-01-01 | LAC @ TOR | ML | LAC ML | 23.9% | — | … pendiente | — | — | 9 | ❌ L | -1.00 |
| 2027-01-01 | LAC @ TOR | Spread | LAC +9.5 | +9.5 | — | … pendiente | — | — | 44 | ❌ L | -1.00 |
| 2027-01-01 | LAC @ TOR | Total | Over 217.5 | 217.5 | — | … pendiente | — | — | 76 | ✅ W | +0.88 |
| 2027-01-01 | ORL @ DET | ML | ORL ML | 30.8% | — | … pendiente | — | — | 13 | ❌ L | -1.00 |
| 2027-01-01 | ORL @ DET | Spread | ORL +6.5 | +6.5 | — | … pendiente | — | — | 39 | ❌ L | -1.00 |
| 2027-01-01 | ORL @ DET | Total | Over 213.5 | 213.5 | — | … pendiente | — | — | 81 | ✅ W | +0.93 |
| 2027-01-01 | SA @ WSH | ML | WSH ML | 19.1% | — | … pendiente | — | — | 4 | ❌ L | -1.00 |
| 2027-01-01 | SA @ WSH | Spread | SA -12.5 | -12.5 | — | … pendiente | — | — | 79 | ✅ W | +0.96 |
| 2027-01-01 | SA @ WSH | Total | Over 216.5 | 216.5 | — | … pendiente | — | — | 86 | ✅ W | +0.93 |
| 2026-12-31 | NY @ PHX | ML | PHX ML | 44.9% | 54.3% | ▲ a favor | +9.42 | RLM | 35 | ✅ W | +1.14 |
| 2026-12-31 | NY @ PHX | Spread | PHX +2.5 | +2.5 | -1.5 | ▲ a favor | +4.00 | — | 46 | ✅ W | +0.89 |
| 2026-12-31 | NY @ PHX | Total | Over 213.5 | 213.5 | 211.5 | ▼ en contra | -2.00 | — | 82 | ✅ W | +0.90 |
| 2026-12-31 | LAL @ NO | ML | NO ML | 19.0% | 19.3% | = sin mov. | +0.31 | RLM | 3 | ❌ L | -1.00 |
| 2026-12-31 | LAL @ NO | Spread | LAL -10.5 | -10.5 | -10.5 | = sin mov. | -0.00 | OFF_MARKET | 74 | ❌ L | -1.00 |
| 2026-12-31 | LAL @ NO | Total | Under 226.5 | 226.5 | 226.5 | = sin mov. | -0.00 | RLM | 32 | ❌ L | -1.00 |
| 2026-12-31 | MIA @ OKC | ML | MIA ML | 45.7% | — | … pendiente | — | — | 31 | ❌ L | -1.00 |
| 2026-12-31 | MIA @ OKC | Spread | OKC -2.5 | -2.5 | — | … pendiente | — | — | 58 | ✅ W | +0.94 |
| 2026-12-31 | MIA @ OKC | Total | Over 227.5 | 227.5 | 226.5 | ▼ en contra | -1.00 | RLM | 69 | ❌ L | -1.00 |
| 2026-12-31 | BKN @ SAC | ML | SAC ML | 36.3% | — | … pendiente | — | — | 11 | ❌ L | -1.00 |
| 2026-12-31 | BKN @ SAC | Spread | BKN -4.5 | -4.5 | — | … pendiente | — | — | 75 | ✅ W | +0.84 |
| 2026-12-31 | BKN @ SAC | Total | Over 224.5 | 224.5 | — | … pendiente | — | — | 54 | ✅ W | +0.87 |
| 2026-12-28 | MIN @ DEN | ML | DEN ML | 63.5% | 68.6% | ▲ a favor | +5.09 | — | 83 | ❌ L | -1.00 |
| 2026-12-28 | MIN @ DEN | Spread | DEN -4.5 | -4.5 | -6.5 | ▲ a favor | +2.00 | OFF_MARKET | 68 | ❌ L | -1.00 |
| 2026-12-28 | MIN @ DEN | Total | Under 229.5 | 229.5 | 230.5 | ▼ en contra | -1.00 | — | 46 | ✅ W | +0.91 |
| 2026-12-28 | GS @ PHX | ML | GS ML | 23.2% | 24.3% | ▲ a favor | +1.06 | — | 23 | ❌ L | -1.00 |
| 2026-12-28 | GS @ PHX | Spread | GS +9.5 | +9.5 | +9.5 | = sin mov. | -0.00 | OFF_MARKET | 47 | ✅ W | +0.96 |
| 2026-12-28 | GS @ PHX | Total | Over 218.5 | 218.5 | 219.5 | ▲ a favor | +1.00 | OFF_MARKET | 61 | ❌ L | -1.00 |
| 2026-12-28 | CLE @ BOS | ML | CLE ML | 23.4% | 22.9% | = sin mov. | -0.44 | — | 11 | ❌ L | -1.00 |
| 2026-12-28 | CLE @ BOS | Spread | BOS -10.5 | -10.5 | -10.5 | = sin mov. | +0.00 | — | 53 | ✅ W | +0.95 |
| 2026-12-28 | CLE @ BOS | Total | Over 222.5 | 222.5 | 221.5 | ▼ en contra | -1.00 | RLM | 65 | ✅ W | +0.90 |
| 2026-12-28 | NO @ TOR | ML | NO ML | 37.7% | 39.2% | ▲ a favor | +1.47 | RLM | 16 | ❌ L | -1.00 |
| 2026-12-28 | NO @ TOR | Spread | NO +4.5 | +4.5 | +4.5 | = sin mov. | -0.00 | RLM | 40 | ❌ L | -1.00 |
| 2026-12-28 | NO @ TOR | Total | Under 223.5 | 223.5 | 222.5 | ▲ a favor | +1.00 | — | 44 | ✅ W | +0.92 |
| 2026-12-27 | MEM @ LAL | ML | LAL ML | 54.5% | 53.2% | ▼ en contra | -1.32 | RLM | 79 | ✅ W | +0.76 |
| 2026-12-27 | MEM @ LAL | Spread | MEM +2.5 | +2.5 | +1.5 | ▲ a favor | +1.00 | OFF_MARKET | 60 | ❌ L | -1.00 |
| 2026-12-27 | MEM @ LAL | Total | Over 221.5 | 221.5 | 223.5 | ▲ a favor | +2.00 | GRADUAL | 68 | ❌ L | -1.00 |
| 2026-12-27 | PHI @ LAC | ML | LAC ML | 23.4% | 20.4% | ▼ en contra | -2.93 | — | 4 | ❌ L | -1.00 |
| 2026-12-27 | PHI @ LAC | Spread | LAC +9.5 | +9.5 | +11.5 | ▼ en contra | -2.00 | OFF_MARKET | 32 | ✅ W | +0.88 |
| 2026-12-27 | PHI @ LAC | Total | Over 220.5 | 220.5 | 220.5 | = sin mov. | +0.00 | — | 71 | ✅ W | +0.91 |
| 2026-12-27 | MIN @ GS | ML | GS ML | 47.9% | 51.0% | ▲ a favor | +3.07 | GRADUAL | 47 | ✅ W | +1.00 |
| 2026-12-27 | MIN @ GS | Spread | GS +1.5 | +1.5 | -1.5 | ▲ a favor | +3.00 | OFF_MARKET | 58 | ✅ W | +0.90 |
| 2026-12-27 | MIN @ GS | Total | Over 228.5 | 228.5 | 229.5 | ▲ a favor | +1.00 | — | 64 | ❌ L | -1.00 |
| 2026-12-27 | IND @ DEN | ML | IND ML | 21.7% | 19.4% | ▼ en contra | -2.36 | GRADUAL | 7 | ❌ L | -1.00 |
| 2026-12-27 | IND @ DEN | Spread | IND +10.5 | +10.5 | +11.5 | ▼ en contra | -1.00 | OFF_MARKET | 51 | ❌ L | -1.00 |
| 2026-12-27 | IND @ DEN | Total | Under 232.5 | 232.5 | 231.5 | ▲ a favor | +1.00 | — | 49 | ✅ W | +0.95 |
| 2026-12-27 | ATL @ SA | ML | ATL ML | 33.3% | 40.0% | ▲ a favor | +6.69 | RLM | 8 | ❌ L | -1.00 |
| 2026-12-27 | ATL @ SA | Spread | ATL +5.5 | +5.5 | +3.5 | ▲ a favor | +2.00 | RLM | 40 | ❌ L | -1.00 |
| 2026-12-27 | ATL @ SA | Total | Under 221.5 | 221.5 | 218.5 | ▲ a favor | +3.00 | — | 35 | ❌ L | -1.00 |
| 2026-12-27 | POR @ DET | ML | POR ML | 45.1% | 46.8% | ▲ a favor | +1.79 | RLM | 28 | ❌ L | -1.00 |
| 2026-12-27 | POR @ DET | Spread | DET -2.5 | -2.5 | -1.5 | ▼ en contra | -1.00 | RLM | 61 | ✅ W | +0.93 |
| 2026-12-27 | POR @ DET | Total | Under 218.5 | 218.5 | — | … pendiente | — | — | 38 | ✅ W | +0.90 |
| 2026-12-27 | BKN @ NY | ML | BKN ML | 19.4% | 22.2% | ▲ a favor | +2.83 | — | 8 | ❌ L | -1.00 |
| 2026-12-27 | BKN @ NY | Spread | BKN +11.5 | +11.5 | +10.5 | ▲ a favor | +1.00 | — | 57 | ✅ W | +0.93 |
| 2026-12-27 | BKN @ NY | Total | Under 212.5 | 212.5 | 212.5 | = sin mov. | -0.00 | — | 34 | ❌ L | -1.00 |
| 2026-12-27 | CHA @ MIA | ML | CHA ML | 23.4% | 22.8% | ▼ en contra | -0.60 | — | 9 | ✅ W | +3.10 |
| 2026-12-27 | CHA @ MIA | Spread | CHA +9.5 | +9.5 | +10.5 | ▼ en contra | -1.00 | — | 53 | ✅ W | +0.91 |
| 2026-12-27 | CHA @ MIA | Total | Over 218.5 | 218.5 | 216.5 | ▼ en contra | -2.00 | RLM | 67 | ✅ W | +0.88 |
| 2026-12-27 | MIL @ ORL | ML | MIL ML | 26.9% | 26.5% | = sin mov. | -0.37 | — | 5 | ❌ L | -1.00 |
| 2026-12-27 | MIL @ ORL | Spread | ORL -8.5 | -8.5 | -8.5 | = sin mov. | +0.00 | — | 74 | ✅ W | +0.91 |
| 2026-12-27 | MIL @ ORL | Total | Under 220.5 | 220.5 | 221.5 | ▼ en contra | -1.00 | — | 42 | ✅ W | +0.93 |
| 2026-12-27 | UTAH @ SAC | ML | SAC ML | 43.7% | 42.9% | ▼ en contra | -0.79 | — | 20 | ❌ L | -1.00 |
| 2026-12-27 | UTAH @ SAC | Spread | SAC +2.5 | +2.5 | — | … pendiente | — | — | 25 | ❌ L | -1.00 |
| 2026-12-27 | UTAH @ SAC | Total | Under 236.5 | 236.5 | 234.5 | ▲ a favor | +2.00 | — | 59 | ❌ L | -1.00 |
| 2026-12-27 | WSH @ CLE | ML | WSH ML | 20.1% | 23.3% | ▲ a favor | +3.16 | RLM | 9 | ❌ L | -1.00 |
| 2026-12-27 | WSH @ CLE | Spread | WSH +11.5 | +11.5 | +10.5 | ▲ a favor | +1.00 | — | 57 | ❌ L | -1.00 |
| 2026-12-27 | WSH @ CLE | Total | Over 228.5 | 228.5 | 227.5 | ▼ en contra | -1.00 | — | 63 | ❌ L | -1.00 |
| 2026-12-27 | OKC @ HOU | ML | OKC ML | 10.8% | — | … pendiente | — | — | 14 | ✅ W | +7.90 |
| 2026-12-27 | OKC @ HOU | Spread | HOU -17.5 | -17.5 | — | … pendiente | — | — | 46 | ❌ L | -1.00 |
| 2026-12-27 | OKC @ HOU | Total | Over 219.5 | 219.5 | — | … pendiente | — | — | 78 | ✅ W | +0.93 |
| 2026-12-26 | MEM @ LAC | ML | LAC ML | 24.9% | 23.4% | ▼ en contra | -1.51 | — | 10 | ❌ L | -1.00 |
| 2026-12-26 | MEM @ LAC | Spread | MEM -8.5 | -8.5 | -9.5 | ▲ a favor | +1.00 | — | 56 | ✅ W | +0.89 |
| 2026-12-26 | MEM @ LAC | Total | Over 219.5 | 219.5 | 222.5 | ▲ a favor | +3.00 | — | 64 | ✅ W | +0.93 |
| 2026-12-26 | DET @ CHI | ML | DET ML | 60.9% | 63.2% | ▲ a favor | +2.26 | GRADUAL | 71 | ✅ W | +0.58 |
| 2026-12-26 | DET @ CHI | Spread | DET -4.5 | -4.5 | -4.5 | = sin mov. | -0.00 | — | 46 | ✅ W | +0.97 |
| 2026-12-26 | DET @ CHI | Total | Over 224.5 | 224.5 | 225.5 | ▲ a favor | +1.00 | RLM | 65 | ❌ L | -1.00 |
| 2026-12-26 | PHX @ DAL | ML | PHX ML | 41.6% | 43.0% | ▲ a favor | +1.44 | RLM | 19 | ❌ L | -1.00 |
| 2026-12-26 | PHX @ DAL | Spread | DAL -3.5 | -3.5 | -2.5 | ▼ en contra | -1.00 | RLM | 74 | ✅ W | +0.95 |
| 2026-12-26 | PHX @ DAL | Total | Over 221.5 | 221.5 | 220.5 | ▼ en contra | -1.00 | RLM | 73 | ✅ W | +0.88 |
| 2026-12-26 | TOR @ ORL | ML | TOR ML | 40.0% | 38.5% | ▼ en contra | -1.53 | — | 18 | ❌ L | -1.00 |
| 2026-12-26 | TOR @ ORL | Spread | ORL -3.5 | -3.5 | -4.5 | ▲ a favor | +1.00 | OFF_MARKET | 72 | ✅ W | +0.87 |
| 2026-12-26 | TOR @ ORL | Total | Over 216.5 | 216.5 | 215.5 | ▼ en contra | -1.00 | — | 72 | ❌ L | -1.00 |
| 2026-12-26 | NO @ BKN | ML | NO ML | 44.9% | 45.7% | ▲ a favor | +0.87 | RLM | 30 | ❌ L | -1.00 |
| 2026-12-26 | NO @ BKN | Spread | BKN -2.5 | -2.5 | — | … pendiente | — | OFF_MARKET | 66 | ✅ W | +0.94 |
| 2026-12-26 | NO @ BKN | Total | Under 225.5 | 225.5 | 223.5 | ▲ a favor | +2.00 | OFF_MARKET | 48 | ✅ W | +0.89 |
| 2026-12-26 | IND @ UTAH | ML | IND ML | 57.3% | — | … pendiente | — | — | 78 | ✅ W | +0.68 |
| 2026-12-26 | IND @ UTAH | Spread | IND -2.5 | -2.5 | — | … pendiente | — | OFF_MARKET | 68 | ✅ W | +0.85 |
| 2026-12-26 | IND @ UTAH | Total | Under 233.5 | 233.5 | 232.5 | ▲ a favor | +1.00 | — | 47 | ✅ W | +0.88 |
| 2026-12-26 | CHA @ ATL | ML | CHA ML | 34.4% | — | … pendiente | — | — | 12 | ✅ W | +1.79 |
| 2026-12-26 | CHA @ ATL | Spread | ATL -5.5 | -5.5 | -5.5 | = sin mov. | +0.00 | — | 64 | ❌ L | -1.00 |
| 2026-12-26 | CHA @ ATL | Total | Over 214.5 | 214.5 | 211.5 | ▼ en contra | -3.00 | RLM | 66 | ✅ W | +0.91 |
| 2026-12-26 | POR @ WSH | ML | WSH ML | 32.5% | — | … pendiente | — | — | 17 | ✅ W | +1.96 |
| 2026-12-26 | POR @ WSH | Spread | POR -6.5 | -6.5 | — | … pendiente | — | — | 62 | ❌ L | -1.00 |
| 2026-12-26 | POR @ WSH | Total | Under 222.5 | 222.5 | — | … pendiente | — | — | 49 | ❌ L | -1.00 |
| 2026-12-23 | GS @ LAC | ML | LAC ML | 39.0% | 38.3% | ▼ en contra | -0.77 | — | 11 | ✅ W | +1.46 |
| 2026-12-23 | GS @ LAC | Spread | GS -4.5 | -4.5 | -4.5 | = sin mov. | -0.00 | — | 46 | ❌ L | -1.00 |
| 2026-12-23 | GS @ LAC | Total | Under 229.5 | 229.5 | 228.5 | ▲ a favor | +1.00 | — | 36 | ✅ W | +0.88 |
| 2026-12-23 | DAL @ SAC | ML | SAC ML | 28.1% | 29.9% | ▲ a favor | +1.82 | — | 4 | ❌ L | -1.00 |
| 2026-12-23 | DAL @ SAC | Spread | DAL -7.5 | -7.5 | -7.5 | = sin mov. | -0.00 | — | 57 | ❌ L | -1.00 |
| 2026-12-23 | DAL @ SAC | Total | Over 228.5 | 228.5 | 226.5 | ▼ en contra | -2.00 | — | 71 | ❌ L | -1.00 |
| 2026-12-23 | DEN @ LAL | ML | DEN ML | 40.1% | 40.9% | ▲ a favor | +0.74 | GRADUAL,RLM | 11 | ✅ W | +1.39 |
| 2026-12-23 | DEN @ LAL | Spread | LAL -3.5 | -3.5 | — | … pendiente | — | — | 55 | ❌ L | -1.00 |
| 2026-12-23 | DEN @ LAL | Total | Under 234.5 | 234.5 | 232.5 | ▲ a favor | +2.00 | — | 29 | ❌ L | -1.00 |
| 2026-12-23 | IND @ PHX | ML | IND ML | 44.9% | 45.1% | = sin mov. | +0.19 | — | 22 | ✅ W | +1.14 |
| 2026-12-23 | IND @ PHX | Spread | IND +2.5 | +2.5 | +2.5 | = sin mov. | -0.00 | — | 51 | ✅ W | +0.90 |
| 2026-12-23 | IND @ PHX | Total | Over 223.5 | 223.5 | 223.5 | = sin mov. | +0.00 | — | 80 | ❌ L | -1.00 |
| 2026-12-23 | MIN @ MIL | ML | MIL ML | 20.9% | — | … pendiente | — | — | 3 | ❌ L | -1.00 |
| 2026-12-23 | MIN @ MIL | Spread | MIN -11.5 | -11.5 | — | … pendiente | — | — | 68 | ❌ L | -1.00 |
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
| 2026-12-23 | HOU @ PHI | Spread | HOU -5.5 | -5.5 | — | … pendiente | — | — | 57 | ✅ W | +0.89 |
| 2026-12-23 | HOU @ PHI | Total | Over 224.5 | 224.5 | — | … pendiente | — | — | 70 | ❌ L | -1.00 |
| 2026-12-23 | POR @ BOS | ML | POR ML | 21.0% | — | … pendiente | — | — | 5 | ❌ L | -1.00 |
| 2026-12-23 | POR @ BOS | Spread | BOS -10.5 | -10.5 | — | … pendiente | — | — | 58 | ❌ L | -1.00 |
| 2026-12-23 | POR @ BOS | Total | Over 215.5 | 215.5 | — | … pendiente | — | — | 86 | ❌ L | -1.00 |
| 2026-12-23 | SA @ BKN | ML | BKN ML | 19.5% | — | … pendiente | — | — | 5 | ❌ L | -1.00 |
| 2026-12-23 | SA @ BKN | Spread | BKN +11.5 | +11.5 | — | … pendiente | — | — | 43 | ✅ W | +0.88 |
| 2026-12-23 | SA @ BKN | Total | Under 215.5 | 215.5 | — | … pendiente | — | — | 14 | ✅ W | +0.90 |
| 2026-12-23 | UTAH @ NY | ML | UTAH ML | 32.0% | — | … pendiente | — | — | 6 | ✅ W | +2.00 |
| 2026-12-23 | UTAH @ NY | Spread | UTAH +6.5 | +6.5 | — | … pendiente | — | — | 54 | ✅ W | +0.86 |
| 2026-12-23 | UTAH @ NY | Total | Over 224.5 | 224.5 | — | … pendiente | — | — | 68 | ✅ W | +0.94 |
| 2026-12-23 | CHA @ ORL | ML | CHA ML | 40.0% | — | … pendiente | — | — | 21 | ✅ W | +1.40 |
| 2026-12-23 | CHA @ ORL | Spread | ORL -3.5 | -3.5 | — | … pendiente | — | — | 55 | ❌ L | -1.00 |
| 2026-12-23 | CHA @ ORL | Total | Over 208.5 | 208.5 | — | … pendiente | — | — | 82 | ✅ W | +0.87 |
| 2026-12-23 | CLE @ WSH | ML | WSH ML | 26.0% | — | … pendiente | — | — | 12 | ❌ L | -1.00 |
| 2026-12-23 | CLE @ WSH | Spread | WSH +8.5 | +8.5 | — | … pendiente | — | — | 63 | ❌ L | -1.00 |
| 2026-12-23 | CLE @ WSH | Total | Over 225.5 | 225.5 | — | … pendiente | — | — | 65 | ✅ W | +0.93 |
| 2026-12-23 | DET @ ATL | ML | ATL ML | 54.8% | — | … pendiente | — | — | 66 | ✅ W | +0.75 |
| 2026-12-23 | DET @ ATL | Spread | DET +2.5 | +2.5 | — | … pendiente | — | — | 53 | ❌ L | -1.00 |
| 2026-12-23 | DET @ ATL | Total | Over 219.5 | 219.5 | — | … pendiente | — | — | 77 | ✅ W | +0.93 |
| 2026-12-22 | DAL @ GS | ML | GS ML | 58.3% | 41.9% | ▼ en contra | -16.37 | RLM | 54 | ❌ L | -1.00 |
| 2026-12-22 | DAL @ GS | Spread | DAL +3.5 | +3.5 | -3.5 | ▲ a favor | +7.00 | OFF_MARKET,RLM | 46 | ✅ W | +0.90 |
| 2026-12-22 | DAL @ GS | Total | Over 227.5 | 227.5 | 221.5 | ▼ en contra | -6.00 | RLM | 72 | ✅ W | +0.91 |
| 2026-12-22 | DET @ OKC | ML | OKC ML | 52.7% | 47.5% | ▼ en contra | -5.25 | RLM | 72 | ❌ L | -1.00 |
| 2026-12-22 | DET @ OKC | Spread | DET +1.5 | +1.5 | -1.5 | ▲ a favor | +3.00 | OFF_MARKET,RLM | 31 | ✅ W | +0.93 |
| 2026-12-22 | DET @ OKC | Total | Over 218.5 | 218.5 | 218.5 | = sin mov. | +0.00 | — | 78 | ✅ W | +0.87 |
| 2026-12-22 | TOR @ WSH | ML | TOR ML | 48.2% | — | … pendiente | — | — | 49 | ❌ L | -1.00 |
| 2026-12-22 | TOR @ WSH | Spread | WSH -1.5 | -1.5 | — | … pendiente | — | — | 61 | ✅ W | +0.93 |
| 2026-12-22 | TOR @ WSH | Total | Under 221.5 | 221.5 | 221.5 | = sin mov. | -0.00 | — | 29 | ✅ W | +0.93 |
| 2026-12-20 | IND @ LAC | ML | IND ML | 61.5% | 62.9% | ▲ a favor | +1.47 | — | 84 | ✅ W | +0.56 |
| 2026-12-20 | IND @ LAC | Spread | IND -4.5 | -4.5 | -5.5 | ▲ a favor | +1.00 | OFF_MARKET | 61 | ✅ W | +0.93 |
| 2026-12-20 | IND @ LAC | Total | Under 223.5 | 223.5 | 225.5 | ▼ en contra | -2.00 | RLM | 22 | ❌ L | -1.00 |
| 2026-12-20 | DET @ BOS | ML | DET ML | 28.2% | 24.4% | ▼ en contra | -3.74 | — | 6 | ❌ L | -1.00 |
| 2026-12-20 | DET @ BOS | Spread | BOS -7.5 | -7.5 | -9.5 | ▲ a favor | +2.00 | — | 67 | ❌ L | -1.00 |
| 2026-12-20 | DET @ BOS | Total | Over 213.5 | 213.5 | 214.5 | ▲ a favor | +1.00 | — | 82 | ✅ W | +0.89 |
| 2026-12-20 | GS @ MIL | ML | GS ML | 64.4% | 59.2% | ▼ en contra | -5.26 | RLM | 93 | ✅ W | +0.49 |
| 2026-12-20 | GS @ MIL | Spread | MIL +5.5 | +5.5 | +3.5 | ▲ a favor | +2.00 | RLM | 20 | ❌ L | -1.00 |
| 2026-12-20 | GS @ MIL | Total | Over 232.5 | 232.5 | 232.5 | = sin mov. | +0.00 | — | 74 | ❌ L | -1.00 |
| 2026-12-20 | OKC @ ATL | ML | OKC ML | 50.7% | 51.1% | = sin mov. | +0.44 | — | 44 | ✅ W | +0.89 |
| 2026-12-20 | OKC @ ATL | Spread | ATL +1.5 | +1.5 | +1.5 | = sin mov. | +0.00 | OFF_MARKET | 66 | ❌ L | -1.00 |
| 2026-12-20 | OKC @ ATL | Total | Over 225.5 | 225.5 | 229.5 | ▲ a favor | +4.00 | — | 71 | ✅ W | +0.95 |
| 2026-12-20 | SA @ NO | ML | NO ML | 23.0% | 21.9% | ▼ en contra | -1.09 | — | 4 | ❌ L | -1.00 |
| 2026-12-20 | SA @ NO | Spread | NO +10.5 | +10.5 | +10.5 | = sin mov. | +0.00 | OFF_MARKET | 46 | ❌ L | -1.00 |
| 2026-12-20 | SA @ NO | Total | Under 225.5 | 225.5 | 225.5 | = sin mov. | -0.00 | RLM | 28 | ✅ W | +0.95 |
| 2026-12-20 | SAC @ MIA | ML | SAC ML | 16.6% | 14.8% | ▼ en contra | -1.79 | — | 3 | ❌ L | -1.00 |
| 2026-12-20 | SAC @ MIA | Spread | SAC +13.5 | +13.5 | +14.5 | ▼ en contra | -1.00 | RLM | 40 | ✅ W | +0.95 |
| 2026-12-20 | SAC @ MIA | Total | Under 232.5 | 232.5 | 233.5 | ▼ en contra | -1.00 | RLM | 27 | ✅ W | +0.92 |
| 2026-12-20 | UTAH @ CLE | ML | CLE ML | 70.5% | 72.6% | ▲ a favor | +2.03 | — | 94 | ✅ W | +0.36 |
| 2026-12-20 | UTAH @ CLE | Spread | UTAH +7.5 | +7.5 | +8.5 | ▼ en contra | -1.00 | RLM | 37 | ✅ W | +0.88 |
| 2026-12-20 | UTAH @ CLE | Total | Over 236.5 | 236.5 | 237.5 | ▲ a favor | +1.00 | — | 63 | ❌ L | -1.00 |
| 2026-12-20 | PHX @ MEM | ML | PHX ML | 36.9% | — | … pendiente | — | GRADUAL | 21 | ✅ W | +1.60 |
| 2026-12-20 | PHX @ MEM | Spread | MEM -5.5 | -5.5 | -5.5 | = sin mov. | +0.00 | GRADUAL,OFF_MARKET | 63 | ❌ L | -1.00 |
| 2026-12-20 | PHX @ MEM | Total | Over 220.5 | 220.5 | — | … pendiente | — | — | 85 | ❌ L | -1.00 |
| 2026-12-20 | HOU @ TOR | ML | TOR ML | 28.7% | 27.8% | ▼ en contra | -0.91 | — | 7 | ✅ W | +2.35 |
| 2026-12-20 | HOU @ TOR | Spread | HOU -7.5 | -7.5 | -8.5 | ▲ a favor | +1.00 | — | 73 | ❌ L | -1.00 |
| 2026-12-20 | HOU @ TOR | Total | Over 223.5 | 223.5 | — | … pendiente | — | — | 82 | ❌ L | -1.00 |
| 2026-12-20 | WSH @ BKN | ML | WSH ML | 42.7% | 44.9% | ▲ a favor | +2.17 | — | 47 | ❌ L | -1.00 |
| 2026-12-20 | WSH @ BKN | Spread | WSH +3.5 | +3.5 | +2.5 | ▲ a favor | +1.00 | — | 63 | ✅ W | +0.85 |
| 2026-12-20 | WSH @ BKN | Total | Over 223.5 | 223.5 | 222.5 | ▼ en contra | -1.00 | RLM | 80 | ❌ L | -1.00 |
| 2026-12-19 | LAL @ DEN | ML | DEN ML | 55.7% | 69.7% | ▲ a favor | +13.97 | RLM | 51 | ❌ L | -1.00 |
| 2026-12-19 | LAL @ DEN | Spread | LAL +2.5 | +2.5 | +6.5 | ▼ en contra | -4.00 | OFF_MARKET,RLM | 65 | ✅ W | +0.91 |
| 2026-12-19 | LAL @ DEN | Total | Over 231.5 | 231.5 | 232.5 | ▲ a favor | +1.00 | — | 79 | ❌ L | -1.00 |
| 2026-12-19 | CHI @ DAL | ML | CHI ML | 32.7% | 32.4% | = sin mov. | -0.26 | — | 23 | ❌ L | -1.00 |
| 2026-12-19 | CHI @ DAL | Spread | CHI +6.5 | +6.5 | +6.5 | = sin mov. | -0.00 | OFF_MARKET | 56 | ❌ L | -1.00 |
| 2026-12-19 | CHI @ DAL | Total | Over 228.5 | 228.5 | 226.5 | ▼ en contra | -2.00 | RLM | 85 | ✅ W | +0.93 |
| 2026-12-19 | ORL @ ATL | ML | ORL ML | 40.1% | 40.0% | = sin mov. | -0.10 | — | 20 | ❌ L | -1.00 |
| 2026-12-19 | ORL @ ATL | Spread | ATL -4.5 | -4.5 | -3.5 | ▼ en contra | -1.00 | RLM | 65 | ✅ W | +0.96 |
| 2026-12-19 | ORL @ ATL | Total | Over 218.5 | 218.5 | 217.5 | ▼ en contra | -1.00 | RLM | 89 | ❌ L | -1.00 |
| 2026-12-19 | POR @ CHA | ML | POR ML | 60.6% | 60.3% | = sin mov. | -0.30 | RLM | 79 | ✅ W | +0.58 |
| 2026-12-19 | POR @ CHA | Spread | CHA +4.5 | +4.5 | +4.5 | = sin mov. | +0.00 | OFF_MARKET,RLM | 37 | ❌ L | -1.00 |
| 2026-12-19 | POR @ CHA | Total | Over 210.5 | 210.5 | 213.5 | ▲ a favor | +3.00 | — | 89 | ✅ W | +0.94 |
| 2026-12-18 | CHI @ SA | ML | CHI ML | 18.2% | 17.7% | ▼ en contra | -0.53 | RLM | 5 | ✅ W | +4.28 |
| 2026-12-18 | CHI @ SA | Spread | CHI +12.5 | +12.5 | +12.5 | = sin mov. | -0.00 | OFF_MARKET | 44 | ✅ W | +0.93 |
| 2026-12-18 | CHI @ SA | Total | Over 223.5 | 223.5 | 224.5 | ▲ a favor | +1.00 | RLM | 85 | ❌ L | -1.00 |
| 2026-12-18 | HOU @ MEM | ML | MEM ML | 34.7% | — | … pendiente | — | — | 14 | ❌ L | -1.00 |
| 2026-12-18 | HOU @ MEM | Spread | MEM +5.5 | +5.5 | — | … pendiente | — | GRADUAL | 41 | ❌ L | -1.00 |
| 2026-12-18 | HOU @ MEM | Total | Over 221.5 | 221.5 | 222.5 | ▲ a favor | +1.00 | — | 88 | ✅ W | +0.93 |
| 2026-12-18 | LAL @ MIN | ML | MIN ML | 56.3% | 54.3% | ▼ en contra | -2.07 | — | 43 | ❌ L | -1.00 |
| 2026-12-18 | LAL @ MIN | Spread | MIN -2.5 | -2.5 | -2.5 | = sin mov. | +0.00 | — | 34 | ❌ L | -1.00 |
| 2026-12-18 | LAL @ MIN | Total | Over 224.5 | 224.5 | 225.5 | ▲ a favor | +1.00 | — | 91 | ✅ W | +0.89 |
| 2026-12-18 | PHX @ MIL | ML | MIL ML | 32.4% | — | … pendiente | — | — | 6 | ❌ L | -1.00 |
| 2026-12-18 | PHX @ MIL | Spread | MIL +7.5 | +7.5 | +6.5 | ▲ a favor | +1.00 | — | 26 | ✅ W | +0.87 |
| 2026-12-18 | PHX @ MIL | Total | Over 226.5 | 226.5 | — | … pendiente | — | — | 82 | ✅ W | +0.89 |
| 2026-12-18 | SAC @ NO | ML | SAC ML | 27.5% | — | … pendiente | — | RLM | 6 | ✅ W | +2.50 |
| 2026-12-18 | SAC @ NO | Spread | NO -8.5 | -8.5 | — | … pendiente | — | OFF_MARKET | 60 | ❌ L | -1.00 |
| 2026-12-18 | SAC @ NO | Total | Under 231.5 | 231.5 | — | … pendiente | — | — | 31 | ❌ L | -1.00 |
| 2026-12-18 | CLE @ DET | ML | DET ML | 50.3% | — | … pendiente | — | — | 45 | ✅ W | +0.91 |
| 2026-12-18 | CLE @ DET | Spread | DET -1.5 | -1.5 | — | … pendiente | — | OFF_MARKET | 36 | ✅ W | +1.00 |
| 2026-12-18 | CLE @ DET | Total | Over 222.5 | 222.5 | — | … pendiente | — | — | 83 | ✅ W | +0.91 |
| 2026-12-18 | ORL @ BKN | ML | BKN ML | 38.7% | 41.7% | ▲ a favor | +3.01 | — | 17 | ❌ L | -1.00 |
| 2026-12-18 | ORL @ BKN | Spread | ORL -4.5 | -4.5 | -3.5 | ▼ en contra | -1.00 | — | 62 | ❌ L | -1.00 |
| 2026-12-18 | ORL @ BKN | Total | Over 213.5 | 213.5 | 214.5 | ▲ a favor | +1.00 | OFF_MARKET | 88 | ❌ L | -1.00 |
| 2026-12-18 | UTAH @ BOS | ML | UTAH ML | 17.5% | 18.0% | = sin mov. | +0.47 | — | 3 | ❌ L | -1.00 |
| 2026-12-18 | UTAH @ BOS | Spread | BOS -12.5 | -12.5 | -12.5 | = sin mov. | +0.00 | OFF_MARKET | 71 | ✅ W | +0.93 |
| 2026-12-18 | UTAH @ BOS | Total | Over 222.5 | 222.5 | 225.5 | ▲ a favor | +3.00 | — | 86 | ✅ W | +0.87 |
| 2026-12-18 | GS @ TOR | ML | GS ML | 56.0% | 58.3% | ▲ a favor | +2.32 | — | 77 | ❌ L | -1.00 |
| 2026-12-18 | GS @ TOR | Spread | GS -2.5 | -2.5 | -3.5 | ▲ a favor | +1.00 | OFF_MARKET | 67 | ❌ L | -1.00 |
| 2026-12-18 | GS @ TOR | Total | Over 224.5 | 224.5 | 227.5 | ▲ a favor | +3.00 | — | 86 | ✅ W | +0.91 |
| 2026-12-18 | LAC @ MIA | ML | LAC ML | 22.4% | 22.9% | ▲ a favor | +0.53 | RLM | 3 | ❌ L | -1.00 |
| 2026-12-18 | LAC @ MIA | Spread | LAC +10.5 | +10.5 | +10.5 | = sin mov. | -0.00 | — | 20 | ❌ L | -1.00 |
| 2026-12-18 | LAC @ MIA | Total | Under 229.5 | 229.5 | 230.5 | ▼ en contra | -1.00 | GRADUAL | 23 | ✅ W | +0.95 |
| 2026-12-18 | NY @ WSH | ML | WSH ML | 30.9% | 24.9% | ▼ en contra | -5.98 | — | 10 | ✅ W | +2.11 |
| 2026-12-18 | NY @ WSH | Spread | WSH +7.5 | +7.5 | +9.5 | ▼ en contra | -2.00 | — | 50 | ✅ W | +0.89 |
| 2026-12-18 | NY @ WSH | Total | Over 219.5 | 219.5 | 220.5 | ▲ a favor | +1.00 | — | 87 | ❌ L | -1.00 |
| 2026-12-18 | OKC @ CHA | ML | CHA ML | 40.1% | — | … pendiente | — | — | 10 | ✅ W | +1.39 |
| 2026-12-18 | OKC @ CHA | Spread | CHA +4.5 | +4.5 | +3.5 | ▲ a favor | +1.00 | OFF_MARKET | 25 | ✅ W | +0.85 |
| 2026-12-18 | OKC @ CHA | Total | Over 212.5 | 212.5 | 210.5 | ▼ en contra | -2.00 | RLM | 88 | ✅ W | +0.93 |
| 2026-12-17 | ATL @ DEN | ML | ATL ML | 38.5% | 39.2% | ▲ a favor | +0.68 | RLM | 15 | ✅ W | +1.49 |
| 2026-12-17 | ATL @ DEN | Spread | ATL +4.5 | +4.5 | +3.5 | ▲ a favor | +1.00 | OFF_MARKET | 34 | ✅ W | +0.89 |
| 2026-12-17 | ATL @ DEN | Total | Under 233.5 | 233.5 | 234.5 | ▼ en contra | -1.00 | OFF_MARKET | 38 | ❌ L | -1.00 |
| 2026-12-17 | DAL @ PHI | ML | DAL ML | 28.0% | 26.2% | ▼ en contra | -1.77 | — | 15 | ❌ L | -1.00 |
| 2026-12-17 | DAL @ PHI | Spread | DAL +7.5 | +7.5 | +7.5 | = sin mov. | -0.00 | OFF_MARKET | 53 | ✅ W | +0.96 |
| 2026-12-17 | DAL @ PHI | Total | Over 225.5 | 225.5 | 223.5 | ▼ en contra | -2.00 | — | 80 | ❌ L | -1.00 |
| 2026-12-17 | POR @ IND | ML | IND ML | 45.9% | 46.8% | ▲ a favor | +0.91 | — | 45 | ❌ L | -1.00 |
| 2026-12-17 | POR @ IND | Spread | IND +2.5 | +2.5 | +1.5 | ▲ a favor | +1.00 | OFF_MARKET | 48 | ❌ L | -1.00 |
| 2026-12-17 | POR @ IND | Total | Under 227.5 | 227.5 | 227.5 | = sin mov. | -0.00 | — | 21 | ✅ W | +0.94 |
| 2026-12-15 | DEN @ POR | ML | DEN ML | 54.1% | — | … pendiente | — | — | 65 | ✅ W | +0.78 |
| 2026-12-15 | DEN @ POR | Spread | DEN -2.5 | -2.5 | — | … pendiente | — | — | 69 | ✅ W | +0.96 |
| 2026-12-15 | DEN @ POR | Total | Under 233.5 | 233.5 | — | … pendiente | — | — | 26 | ✅ W | +0.94 |
| 2026-12-15 | SA @ CLE | ML | SA ML | 63.4% | — | … pendiente | — | — | 85 | ✅ W | +0.52 |
| 2026-12-15 | SA @ CLE | Spread | SA -4.5 | -4.5 | — | … pendiente | — | — | 75 | ❌ L | -1.00 |
| 2026-12-15 | SA @ CLE | Total | Under 224.5 | 224.5 | — | … pendiente | — | — | 12 | ❌ L | -1.00 |
| 2026-12-14 | NO @ LAL | ML | LAL ML | 68.8% | 71.3% | ▲ a favor | +2.43 | — | 90 | ✅ W | +0.40 |
| 2026-12-14 | NO @ LAL | Spread | LAL -6.5 | -6.5 | -7.5 | ▲ a favor | +1.00 | — | 44 | ✅ W | +0.91 |
| 2026-12-14 | NO @ LAL | Total | Under 228.5 | 228.5 | 225.5 | ▲ a favor | +3.00 | RLM | 22 | ✅ W | +0.91 |
| 2026-12-14 | ATL @ PHX | ML | ATL ML | 43.7% | 47.7% | ▲ a favor | +4.05 | — | 53 | ❌ L | -1.00 |
| 2026-12-14 | ATL @ PHX | Spread | ATL +2.5 | +2.5 | +1.5 | ▲ a favor | +1.00 | — | 64 | ❌ L | -1.00 |
| 2026-12-14 | ATL @ PHX | Total | Over 222.5 | 222.5 | 222.5 | = sin mov. | +0.00 | — | 81 | ✅ W | +0.88 |
| 2026-12-14 | MIN @ UTAH | ML | UTAH ML | 34.3% | 35.8% | ▲ a favor | +1.52 | RLM | 11 | ❌ L | -1.00 |
| 2026-12-14 | MIN @ UTAH | Spread | MIN -4.5 | -4.5 | -5.5 | ▲ a favor | +1.00 | OFF_MARKET,RLM | 66 | ❌ L | -1.00 |
| 2026-12-14 | MIN @ UTAH | Total | Over 223.5 | 223.5 | 228.5 | ▲ a favor | +5.00 | — | 80 | ✅ W | +0.93 |
| 2026-12-14 | NY @ HOU | ML | HOU ML | 61.6% | 57.7% | ▼ en contra | -3.93 | RLM | 82 | ❌ L | -1.00 |
| 2026-12-14 | NY @ HOU | Spread | HOU -4.5 | -4.5 | -3.5 | ▼ en contra | -1.00 | OFF_MARKET,RLM | 68 | ❌ L | -1.00 |
| 2026-12-14 | NY @ HOU | Total | Over 212.5 | 212.5 | 215.5 | ▲ a favor | +3.00 | — | 86 | ✅ W | +0.91 |
| 2026-12-14 | GS @ MEM | ML | MEM ML | 47.8% | 50.3% | ▲ a favor | +2.53 | — | 26 | ✅ W | +1.01 |
| 2026-12-14 | GS @ MEM | Spread | MEM +1.5 | +1.5 | -1.5 | ▲ a favor | +3.00 | OFF_MARKET,RLM | 31 | ✅ W | +0.91 |
| 2026-12-14 | GS @ MEM | Total | Under 223.5 | 223.5 | 224.5 | ▼ en contra | -1.00 | — | 23 | ❌ L | -1.00 |
| 2026-12-14 | MIA @ CHI | ML | CHI ML | 28.1% | 26.0% | ▼ en contra | -2.05 | — | 9 | ❌ L | -1.00 |
| 2026-12-14 | MIA @ CHI | Spread | MIA -7.5 | -7.5 | -8.5 | ▲ a favor | +1.00 | — | 60 | ❌ L | -1.00 |
| 2026-12-14 | MIA @ CHI | Total | Over 234.5 | 234.5 | 233.5 | ▼ en contra | -1.00 | OFF_MARKET,RLM | 66 | ✅ W | +0.89 |
| 2026-12-14 | MIL @ DAL | ML | DAL ML | 71.0% | 71.7% | ▲ a favor | +0.69 | — | 93 | ✅ W | +0.35 |
| 2026-12-14 | MIL @ DAL | Spread | DAL -7.5 | -7.5 | -7.5 | = sin mov. | +0.00 | — | 73 | ✅ W | +0.88 |
| 2026-12-14 | MIL @ DAL | Total | Over 231.5 | 231.5 | 232.5 | ▲ a favor | +1.00 | — | 61 | ❌ L | -1.00 |
| 2026-12-14 | WSH @ BOS | ML | BOS ML | 78.7% | 72.5% | ▼ en contra | -6.17 | RLM | 91 | ✅ W | +0.22 |
| 2026-12-14 | WSH @ BOS | Spread | BOS -10.5 | -10.5 | -8.5 | ▼ en contra | -2.00 | — | 44 | ✅ W | +0.85 |
| 2026-12-14 | WSH @ BOS | Total | Over 213.5 | 213.5 | 212.5 | ▼ en contra | -1.00 | — | 84 | ✅ W | +0.93 |
| 2026-12-14 | BKN @ DET | ML | DET ML | 73.5% | 75.0% | ▲ a favor | +1.58 | — | 91 | ❌ L | -1.00 |
| 2026-12-14 | BKN @ DET | Spread | DET -8.5 | -8.5 | -9.5 | ▲ a favor | +1.00 | OFF_MARKET | 50 | ❌ L | -1.00 |
| 2026-12-14 | BKN @ DET | Total | Over 212.5 | 212.5 | 213.5 | ▲ a favor | +1.00 | — | 81 | ✅ W | +0.89 |
| 2026-12-14 | PHI @ ORL | ML | ORL ML | 44.9% | 46.8% | ▲ a favor | +1.90 | RLM | 24 | ✅ W | +1.14 |
| 2026-12-14 | PHI @ ORL | Spread | ORL +2.5 | +2.5 | +1.5 | ▲ a favor | +1.00 | RLM | 27 | ✅ W | +0.88 |
| 2026-12-14 | PHI @ ORL | Total | Over 210.5 | 210.5 | 210.5 | = sin mov. | +0.00 | — | 81 | ✅ W | +0.91 |
| 2026-12-14 | TOR @ CHA | ML | TOR ML | 52.5% | 50.2% | ▼ en contra | -2.30 | — | 73 | ❌ L | -1.00 |
| 2026-12-14 | TOR @ CHA | Spread | TOR -1.5 | -1.5 | -1.5 | = sin mov. | -0.00 | — | 75 | ❌ L | -1.00 |
| 2026-12-14 | TOR @ CHA | Total | Over 210.5 | 210.5 | 211.5 | ▲ a favor | +1.00 | — | 81 | ❌ L | -1.00 |
| 2026-12-12 | ATL @ POR | ML | ATL ML | 48.2% | — | … pendiente | — | RLM | 37 | ✅ W | +0.99 |
| 2026-12-12 | ATL @ POR | Spread | ATL +1.5 | +1.5 | +1.5 | = sin mov. | -0.00 | RLM | 36 | ✅ W | +0.87 |
| 2026-12-12 | ATL @ POR | Total | Under 228.5 | 228.5 | 228.5 | = sin mov. | -0.00 | OFF_MARKET | 31 | ❌ L | -1.00 |
| 2026-12-12 | DEN @ UTAH | ML | UTAH ML | 34.3% | 33.1% | ▼ en contra | -1.16 | — | 12 | ❌ L | -1.00 |
| 2026-12-12 | DEN @ UTAH | Spread | UTAH +5.5 | +5.5 | +5.5 | = sin mov. | +0.00 | RLM | 39 | ❌ L | -1.00 |
| 2026-12-12 | DEN @ UTAH | Total | Under 236.5 | 236.5 | 236.5 | = sin mov. | -0.00 | — | 43 | ❌ L | -1.00 |
| 2026-12-12 | MIN @ PHX | ML | MIN ML | 54.3% | 51.5% | ▼ en contra | -2.73 | RLM | 70 | ✅ W | +0.77 |
| 2026-12-12 | MIN @ PHX | Spread | PHX +2.5 | +2.5 | +1.5 | ▲ a favor | +1.00 | OFF_MARKET,RLM | 37 | ❌ L | -1.00 |
| 2026-12-12 | MIN @ PHX | Total | Over 215.5 | 215.5 | 215.5 | = sin mov. | +0.00 | RLM | 75 | ✅ W | +0.87 |
| 2026-12-12 | NY @ MIA | ML | NY ML | 44.7% | 47.8% | ▲ a favor | +3.13 | RLM | 21 | ❌ L | -1.00 |
| 2026-12-12 | NY @ MIA | Spread | NY +2.5 | +2.5 | +1.5 | ▲ a favor | +1.00 | RLM | 23 | ❌ L | -1.00 |
| 2026-12-12 | NY @ MIA | Total | Over 224.5 | 224.5 | 220.5 | ▼ en contra | -4.00 | RLM | 80 | ❌ L | -1.00 |
| 2026-12-12 | GS @ CLE | ML | GS ML | 42.9% | — | … pendiente | — | — | 63 | ✅ W | +1.24 |
| 2026-12-12 | GS @ CLE | Spread | GS +3.5 | +3.5 | — | … pendiente | — | — | 72 | ✅ W | +0.87 |
| 2026-12-12 | GS @ CLE | Total | Under 233.5 | 233.5 | — | … pendiente | — | — | 35 | ✅ W | +0.89 |
| 2026-12-12 | ORL @ PHI | ML | ORL ML | 41.7% | — | … pendiente | — | — | 14 | ✅ W | +1.30 |
| 2026-12-12 | ORL @ PHI | Spread | ORL +3.5 | +3.5 | — | … pendiente | — | — | 21 | ✅ W | +0.88 |
| 2026-12-12 | ORL @ PHI | Total | Over 215.5 | 215.5 | — | … pendiente | — | — | 81 | ✅ W | +0.94 |
| 2026-12-12 | CHA @ WSH | ML | CHA ML | 49.0% | — | … pendiente | — | — | 27 | ✅ W | +0.96 |
| 2026-12-12 | CHA @ WSH | Spread | CHA +1.5 | +1.5 | — | … pendiente | — | — | 18 | ✅ W | +0.86 |
| 2026-12-12 | CHA @ WSH | Total | Over 217.5 | 217.5 | — | … pendiente | — | — | 79 | ❌ L | -1.00 |
| 2026-12-12 | MIL @ MEM | ML | MIL ML | 23.7% | — | … pendiente | — | — | 14 | ❌ L | -1.00 |
| 2026-12-12 | MIL @ MEM | Spread | MIL +9.5 | +9.5 | — | … pendiente | — | — | 38 | ❌ L | -1.00 |
| 2026-12-12 | MIL @ MEM | Total | Under 226.5 | 226.5 | — | … pendiente | — | — | 37 | ❌ L | -1.00 |
| 2026-12-11 | SA @ BOS | ML | BOS ML | 45.7% | 44.9% | ▼ en contra | -0.87 | RLM | 34 | ✅ W | +1.10 |
| 2026-12-11 | SA @ BOS | Spread | BOS +1.5 | +1.5 | +2.5 | ▼ en contra | -1.00 | — | 40 | ✅ W | +0.91 |
| 2026-12-11 | SA @ BOS | Total | Over 211.5 | 211.5 | 213.5 | ▲ a favor | +2.00 | — | 81 | ❌ L | -1.00 |
| 2026-12-08 | SA @ MEM | ML | SA ML | 74.9% | 76.7% | ▲ a favor | +1.76 | — | 91 | ✅ W | +0.28 |
| 2026-12-08 | SA @ MEM | Spread | SA -8.5 | -8.5 | -9.5 | ▲ a favor | +1.00 | OFF_MARKET | 58 | ✅ W | +0.93 |
| 2026-12-08 | SA @ MEM | Total | Over 219.5 | 219.5 | 217.5 | ▼ en contra | -2.00 | RLM | 84 | ❌ L | -1.00 |
| 2026-12-08 | BOS @ ATL | ML | ATL ML | 36.3% | — | … pendiente | — | — | 23 | ❌ L | -1.00 |
| 2026-12-08 | BOS @ ATL | Spread | ATL +5.5 | +5.5 | +5.5 | = sin mov. | +0.00 | — | 50 | ❌ L | -1.00 |
| 2026-12-08 | BOS @ ATL | Total | Under 216.5 | 216.5 | 217.5 | ▼ en contra | -1.00 | — | 28 | ✅ W | +0.89 |
| 2026-12-04 | SA @ DAL | ML | SA ML | 74.4% | 73.5% | ▼ en contra | -0.90 | — | 91 | ✅ W | +0.29 |
| 2026-12-04 | SA @ DAL | Spread | SA -8.5 | -8.5 | -8.5 | = sin mov. | -0.00 | — | 56 | ❌ L | -1.00 |
| 2026-12-04 | SA @ DAL | Total | Over 224.5 | 224.5 | 224.5 | = sin mov. | +0.00 | — | 77 | ✅ W | +0.91 |
| 2026-12-04 | PHI @ ATL | ML | ATL ML | 48.2% | 48.9% | ▲ a favor | +0.66 | — | 18 | ✅ W | +0.99 |
| 2026-12-04 | PHI @ ATL | Spread | ATL +1.5 | +1.5 | +1.5 | = sin mov. | +0.00 | — | 23 | ✅ W | +0.91 |
| 2026-12-04 | PHI @ ATL | Total | Under 227.5 | 227.5 | 227.5 | = sin mov. | -0.00 | GRADUAL,RLM | 38 | ✅ W | +0.91 |
| 2026-12-03 | UTAH @ POR | ML | POR ML | 77.7% | — | … pendiente | — | — | 87 | ✅ W | +0.24 |
| 2026-12-03 | UTAH @ POR | Spread | POR -10.5 | -10.5 | — | … pendiente | — | — | 39 | ❌ L | -1.00 |
| 2026-12-03 | UTAH @ POR | Total | Under 225.5 | 225.5 | — | … pendiente | — | — | 40 | ❌ L | -1.00 |
| 2026-12-03 | CLE @ CHI | ML | CHI ML | 40.7% | — | … pendiente | — | — | 43 | ❌ L | -1.00 |
| 2026-12-03 | CLE @ CHI | Spread | CHI +3.5 | +3.5 | — | … pendiente | — | — | 63 | ❌ L | -1.00 |
| 2026-12-03 | CLE @ CHI | Total | Over 236.5 | 236.5 | — | … pendiente | — | — | 54 | ❌ L | -1.00 |
| 2026-12-03 | WSH @ MIA | ML | MIA ML | 78.6% | — | … pendiente | — | — | 90 | ✅ W | +0.22 |
| 2026-12-03 | WSH @ MIA | Spread | MIA -10.5 | -10.5 | — | … pendiente | — | — | 58 | ❌ L | -1.00 |
| 2026-12-03 | WSH @ MIA | Total | Over 231.5 | 231.5 | — | … pendiente | — | — | 59 | ✅ W | +0.90 |
| 2026-12-02 | MIN @ LAC | ML | MIN ML | 65.7% | — | … pendiente | — | — | 81 | ✅ W | +0.46 |
| 2026-12-02 | MIN @ LAC | Spread | MIN -5.5 | -5.5 | — | … pendiente | — | — | 64 | ❌ L | -1.00 |
| 2026-12-02 | MIN @ LAC | Total | Under 214.5 | 214.5 | — | … pendiente | — | — | 19 | ❌ L | -1.00 |
| 2026-12-02 | SAC @ PHX | ML | SAC ML | 22.9% | — | … pendiente | — | — | 12 | ❌ L | -1.00 |
| 2026-12-02 | SAC @ PHX | Spread | PHX -9.5 | -9.5 | — | … pendiente | — | — | 47 | ✅ W | +0.89 |
| 2026-12-02 | SAC @ PHX | Total | Over 221.5 | 221.5 | — | … pendiente | — | — | 51 | ❌ L | -1.00 |
| 2026-12-02 | IND @ ATL | ML | IND ML | 34.3% | — | … pendiente | — | — | 31 | ✅ W | +1.80 |
| 2026-12-02 | IND @ ATL | Spread | ATL -5.5 | -5.5 | — | … pendiente | — | — | 37 | ❌ L | -1.00 |
| 2026-12-02 | IND @ ATL | Total | Under 227.5 | 227.5 | — | … pendiente | — | — | 58 | ❌ L | -1.00 |
| 2026-12-02 | LAL @ NO | ML | NO ML | 24.1% | — | … pendiente | — | — | 8 | ❌ L | -1.00 |
| 2026-12-02 | LAL @ NO | Spread | NO +9.5 | +9.5 | — | … pendiente | — | — | 37 | ✅ W | +0.85 |
| 2026-12-02 | LAL @ NO | Total | Under 229.5 | 229.5 | — | … pendiente | — | — | 55 | ❌ L | -1.00 |
| 2026-12-02 | NY @ MIL | ML | NY ML | 71.0% | — | … pendiente | — | — | 84 | ❌ L | -1.00 |
| 2026-12-02 | NY @ MIL | Spread | NY -7.5 | -7.5 | — | … pendiente | — | — | 47 | ❌ L | -1.00 |
| 2026-12-02 | NY @ MIL | Total | Over 220.5 | 220.5 | — | … pendiente | — | — | 72 | ❌ L | -1.00 |
| 2026-12-02 | TOR @ SA | ML | TOR ML | 15.9% | — | … pendiente | — | — | 11 | ❌ L | -1.00 |
| 2026-12-02 | TOR @ SA | Spread | TOR +13.5 | +13.5 | — | … pendiente | — | — | 65 | ✅ W | +0.95 |
| 2026-12-02 | TOR @ SA | Total | Over 215.5 | 215.5 | — | … pendiente | — | — | 88 | ✅ W | +0.94 |
| 2026-12-02 | BKN @ OKC | ML | OKC ML | 80.3% | 81.8% | ▲ a favor | +1.45 | — | 88 | ❌ L | -1.00 |
| 2026-12-02 | BKN @ OKC | Spread | OKC -11.5 | -11.5 | -12.5 | ▲ a favor | +1.00 | — | 44 | ❌ L | -1.00 |
| 2026-12-02 | BKN @ OKC | Total | Over 222.5 | 222.5 | 223.5 | ▲ a favor | +1.00 | — | 67 | ✅ W | +0.94 |
| 2026-12-02 | ORL @ DAL | ML | DAL ML | 50.0% | 51.0% | ▲ a favor | +1.00 | — | 69 | ❌ L | -1.00 |
| 2026-12-02 | ORL @ DAL | Spread | DAL +1.5 | +1.5 | -1.5 | ▲ a favor | +3.00 | — | 68 | ❌ L | -1.00 |
| 2026-12-02 | ORL @ DAL | Total | Over 220.5 | 220.5 | 218.5 | ▼ en contra | -2.00 | — | 74 | ❌ L | -1.00 |
| 2026-12-02 | CHA @ BOS | ML | CHA ML | 17.3% | 17.7% | = sin mov. | +0.36 | — | 9 | ❌ L | -1.00 |
| 2026-12-02 | CHA @ BOS | Spread | CHA +13.5 | +13.5 | +11.5 | ▲ a favor | +2.00 | — | 41 | ✅ W | +0.88 |
| 2026-12-02 | CHA @ BOS | Total | Over 205.5 | 205.5 | 204.5 | ▼ en contra | -1.00 | — | 86 | ❌ L | -1.00 |
| 2026-12-02 | DEN @ PHI | ML | PHI ML | 32.5% | — | … pendiente | — | — | 61 | ✅ W | +1.96 |
| 2026-12-02 | DEN @ PHI | Spread | PHI +6.5 | +6.5 | — | … pendiente | — | — | 78 | ✅ W | +0.95 |
| 2026-12-02 | DEN @ PHI | Total | Under 227.5 | 227.5 | — | … pendiente | — | — | 47 | ✅ W | +0.91 |
| 2026-12-02 | MEM @ DET | ML | MEM ML | 31.5% | — | … pendiente | — | — | 28 | ❌ L | -1.00 |
| 2026-12-02 | MEM @ DET | Spread | MEM +6.5 | +6.5 | — | … pendiente | — | — | 69 | ❌ L | -1.00 |
| 2026-12-02 | MEM @ DET | Total | Over 216.5 | 216.5 | — | … pendiente | — | — | 74 | ❌ L | -1.00 |
| 2026-12-01 | MIN @ POR | ML | MIN ML | 43.8% | 44.9% | ▲ a favor | +1.02 | — | 25 | ✅ W | +1.19 |
| 2026-12-01 | MIN @ POR | Spread | MIN +3.5 | +3.5 | +2.5 | ▲ a favor | +1.00 | RLM | 32 | ✅ W | +0.91 |
| 2026-12-01 | MIN @ POR | Total | Under 221.5 | 221.5 | 217.5 | ▲ a favor | +4.00 | RLM | 22 | ✅ W | +0.87 |
| 2026-12-01 | UTAH @ GS | ML | GS ML | 61.7% | 62.3% | ▲ a favor | +0.60 | — | 82 | ❌ L | -1.00 |
| 2026-12-01 | UTAH @ GS | Spread | GS -4.5 | -4.5 | -4.5 | = sin mov. | +0.00 | OFF_MARKET,RLM | 63 | ❌ L | -1.00 |
| 2026-12-01 | UTAH @ GS | Total | Over 215.5 | 215.5 | 216.5 | ▲ a favor | +1.00 | — | 77 | ✅ W | +0.91 |
| 2026-12-01 | LAC @ PHX | ML | LAC ML | 32.8% | 31.5% | ▼ en contra | -1.30 | — | 11 | ✅ W | +1.93 |
| 2026-12-01 | LAC @ PHX | Spread | LAC +6.5 | +6.5 | +6.5 | = sin mov. | -0.00 | — | 32 | ✅ W | +0.89 |
| 2026-12-01 | LAC @ PHX | Total | Under 221.5 | 221.5 | 222.5 | ▼ en contra | -1.00 | — | 31 | ✅ W | +0.91 |
| 2026-12-01 | TOR @ HOU | ML | TOR ML | 33.2% | 34.3% | ▲ a favor | +1.05 | — | 8 | ❌ L | -1.00 |
| 2026-12-01 | TOR @ HOU | Spread | HOU -6.5 | -6.5 | -5.5 | ▼ en contra | -1.00 | — | 79 | ❌ L | -1.00 |
| 2026-12-01 | TOR @ HOU | Total | Over 214.5 | 214.5 | 214.5 | = sin mov. | +0.00 | — | 80 | ✅ W | +0.89 |
| 2026-12-01 | NY @ CHI | ML | CHI ML | 27.7% | 26.6% | ▼ en contra | -1.07 | — | 11 | ✅ W | +2.47 |
| 2026-12-01 | NY @ CHI | Spread | CHI +7.5 | +7.5 | +8.5 | ▼ en contra | -1.00 | — | 47 | ✅ W | +0.91 |
| 2026-12-01 | NY @ CHI | Total | Over 220.5 | 220.5 | 221.5 | ▲ a favor | +1.00 | — | 75 | ✅ W | +0.88 |
| 2026-12-01 | ATL @ MIA | ML | MIA ML | 54.3% | 60.5% | ▲ a favor | +6.20 | — | 80 | ✅ W | +0.77 |
| 2026-12-01 | ATL @ MIA | Spread | MIA -2.5 | -2.5 | -4.5 | ▲ a favor | +2.00 | — | 71 | ✅ W | +0.88 |
| 2026-12-01 | ATL @ MIA | Total | Under 236.5 | 236.5 | 235.5 | ▲ a favor | +1.00 | — | 45 | ✅ W | +0.93 |
| 2026-12-01 | IND @ CLE | ML | CLE ML | 58.8% | 59.3% | = sin mov. | +0.48 | — | 87 | ❌ L | -1.00 |
| 2026-12-01 | IND @ CLE | Spread | CLE -3.5 | -3.5 | -3.5 | = sin mov. | +0.00 | — | 74 | ❌ L | -1.00 |
| 2026-12-01 | IND @ CLE | Total | Under 236.5 | 236.5 | 238.5 | ▼ en contra | -2.00 | — | 51 | ✅ W | +0.91 |
| 2026-12-01 | MEM @ PHI | ML | MEM ML | 33.8% | 38.4% | ▲ a favor | +4.60 | RLM | 10 | ❌ L | -1.00 |
| 2026-12-01 | MEM @ PHI | Spread | MEM +5.5 | +5.5 | +4.5 | ▲ a favor | +1.00 | RLM | 27 | ❌ L | -1.00 |
| 2026-12-01 | MEM @ PHI | Total | Over 228.5 | 228.5 | 225.5 | ▼ en contra | -3.00 | OFF_MARKET,RLM | 65 | ❌ L | -1.00 |
| 2026-11-30 | NO @ SAC | ML | SAC ML | 43.7% | 46.8% | ▲ a favor | +3.10 | OFF_MARKET | 23 | ❌ L | -1.00 |
| 2026-11-30 | NO @ SAC | Spread | SAC +2.5 | +2.5 | +1.5 | ▲ a favor | +1.00 | — | 28 | ❌ L | -1.00 |
| 2026-11-30 | NO @ SAC | Total | Under 227.5 | 227.5 | 232.5 | ▼ en contra | -5.00 | — | 36 | ✅ W | +0.95 |
| 2026-11-30 | BOS @ DAL | ML | DAL ML | 42.8% | — | … pendiente | — | — | 30 | ❌ L | -1.00 |
| 2026-11-30 | BOS @ DAL | Spread | DAL +3.5 | +3.5 | — | … pendiente | — | — | 40 | ❌ L | -1.00 |
| 2026-11-30 | BOS @ DAL | Total | Under 216.5 | 216.5 | — | … pendiente | — | — | 19 | ❌ L | -1.00 |
| 2026-11-30 | SA @ MIL | ML | SA ML | 84.1% | — | … pendiente | — | — | 90 | ❌ L | -1.00 |
| 2026-11-30 | SA @ MIL | Spread | SA -13.5 | -13.5 | — | … pendiente | — | — | 68 | ❌ L | -1.00 |
| 2026-11-30 | SA @ MIL | Total | Under 224.5 | 224.5 | — | … pendiente | — | — | 22 | ❌ L | -1.00 |
| 2026-11-30 | LAL @ HOU | ML | HOU ML | 68.1% | — | … pendiente | — | — | 56 | ✅ W | +0.41 |
| 2026-11-30 | LAL @ HOU | Spread | HOU -6.5 | -6.5 | — | … pendiente | — | — | 30 | ❌ L | -1.00 |
| 2026-11-30 | LAL @ HOU | Total | Over 221.5 | 221.5 | — | … pendiente | — | — | 86 | ❌ L | -1.00 |
| 2026-11-30 | OKC @ BKN | ML | BKN ML | 26.0% | — | … pendiente | — | — | 18 | ❌ L | -1.00 |
| 2026-11-30 | OKC @ BKN | Spread | OKC -8.5 | -8.5 | — | … pendiente | — | — | 45 | ❌ L | -1.00 |
| 2026-11-30 | OKC @ BKN | Total | Over 225.5 | 225.5 | — | … pendiente | — | — | 83 | ❌ L | -1.00 |
| 2026-11-30 | DEN @ DET | ML | DEN ML | 46.8% | — | … pendiente | — | — | 56 | ❌ L | -1.00 |
| 2026-11-30 | DEN @ DET | Spread | DEN +1.5 | +1.5 | — | … pendiente | — | — | 56 | ❌ L | -1.00 |
| 2026-11-30 | DEN @ DET | Total | Over 218.5 | 218.5 | — | … pendiente | — | — | 84 | ❌ L | -1.00 |
| 2026-11-30 | WSH @ CHA | ML | CHA ML | 57.3% | — | … pendiente | — | — | 49 | ✅ W | +0.68 |
| 2026-11-30 | WSH @ CHA | Spread | CHA -3.5 | -3.5 | — | … pendiente | — | — | 41 | ✅ W | +0.96 |
| 2026-11-30 | WSH @ CHA | Total | Over 214.5 | 214.5 | — | … pendiente | — | — | 80 | ✅ W | +0.91 |
| 2026-11-29 | MIN @ SAC | ML | MIN ML | 73.4% | 76.7% | ▲ a favor | +3.29 | — | 91 | ✅ W | +0.31 |
| 2026-11-29 | MIN @ SAC | Spread | MIN -7.5 | -7.5 | -9.5 | ▲ a favor | +2.00 | OFF_MARKET | 63 | ✅ W | +0.87 |
| 2026-11-29 | MIN @ SAC | Total | Under 220.5 | 220.5 | 217.5 | ▲ a favor | +3.00 | RLM | 28 | ✅ W | +0.91 |
| 2026-11-29 | LAC @ GS | ML | GS ML | 57.3% | — | … pendiente | — | RLM | 70 | ✅ W | +0.68 |
| 2026-11-29 | LAC @ GS | Spread | GS -2.5 | -2.5 | — | … pendiente | — | — | 45 | ❌ L | -1.00 |
| 2026-11-29 | LAC @ GS | Total | Under 216.5 | 216.5 | 215.5 | ▲ a favor | +1.00 | RLM | 31 | ✅ W | +0.87 |
| 2026-11-29 | ATL @ NY | ML | ATL ML | 32.5% | 35.6% | ▲ a favor | +3.11 | RLM | 16 | ✅ W | +1.96 |
| 2026-11-29 | ATL @ NY | Spread | NY -5.5 | -5.5 | -5.5 | = sin mov. | +0.00 | — | 54 | ❌ L | -1.00 |
| 2026-11-29 | ATL @ NY | Total | Under 217.5 | 217.5 | 218.5 | ▼ en contra | -1.00 | — | 25 | ❌ L | -1.00 |
| 2026-11-29 | DEN @ TOR | ML | TOR ML | 39.7% | 42.7% | ▲ a favor | +3.01 | RLM | 15 | ✅ W | +1.42 |
| 2026-11-29 | DEN @ TOR | Spread | TOR +3.5 | +3.5 | +2.5 | ▲ a favor | +1.00 | OFF_MARKET,RLM | 19 | ✅ W | +0.91 |
| 2026-11-29 | DEN @ TOR | Total | Over 223.5 | 223.5 | — | … pendiente | — | — | 79 | ❌ L | -1.00 |
| 2026-11-29 | NO @ POR | ML | POR ML | 78.7% | 78.2% | = sin mov. | -0.48 | — | 96 | ✅ W | +0.22 |
| 2026-11-29 | NO @ POR | Spread | POR -10.5 | -10.5 | -10.5 | = sin mov. | +0.00 | — | 75 | ❌ L | -1.00 |
| 2026-11-29 | NO @ POR | Total | Under 229.5 | 229.5 | 228.5 | ▲ a favor | +1.00 | RLM | 39 | ✅ W | +0.93 |
| 2026-11-29 | ORL @ DET | ML | ORL ML | 36.3% | 37.7% | ▲ a favor | +1.31 | — | 20 | ✅ W | +1.64 |
| 2026-11-29 | ORL @ DET | Spread | ORL +4.5 | +4.5 | +4.5 | = sin mov. | -0.00 | OFF_MARKET | 40 | ✅ W | +0.91 |
| 2026-11-29 | ORL @ DET | Total | Over 208.5 | 208.5 | 206.5 | ▼ en contra | -2.00 | RLM | 82 | ✅ W | +0.91 |
| 2026-11-29 | PHX @ UTAH | ML | PHX ML | 64.3% | 62.3% | ▼ en contra | -1.97 | RLM | 90 | ❌ L | -1.00 |
| 2026-11-29 | PHX @ UTAH | Spread | PHX -4.5 | -4.5 | -4.5 | = sin mov. | -0.00 | — | 82 | ❌ L | -1.00 |
| 2026-11-29 | PHX @ UTAH | Total | Under 222.5 | 222.5 | 221.5 | ▲ a favor | +1.00 | RLM | 31 | ✅ W | +0.89 |
| 2026-11-29 | BOS @ SA | ML | SA ML | 63.6% | 60.9% | ▼ en contra | -2.69 | RLM | 79 | ✅ W | +0.51 |
| 2026-11-29 | BOS @ SA | Spread | SA -4.5 | -4.5 | -3.5 | ▼ en contra | -1.00 | OFF_MARKET,RLM | 74 | ✅ W | +0.89 |
| 2026-11-29 | BOS @ SA | Total | Under 213.5 | 213.5 | 214.5 | ▼ en contra | -1.00 | — | 22 | ❌ L | -1.00 |
| 2026-11-29 | LAL @ MEM | ML | MEM ML | 39.0% | 35.7% | ▼ en contra | -3.34 | — | 13 | ❌ L | -1.00 |
| 2026-11-29 | LAL @ MEM | Spread | MEM +3.5 | +3.5 | +4.5 | ▼ en contra | -1.00 | — | 34 | ❌ L | -1.00 |
| 2026-11-29 | LAL @ MEM | Total | Under 228.5 | 228.5 | 229.5 | ▼ en contra | -1.00 | RLM | 33 | ✅ W | +0.91 |
| 2026-11-29 | MIA @ CLE | ML | MIA ML | 50.6% | 48.2% | ▼ en contra | -2.31 | — | 60 | ✅ W | +0.90 |
| 2026-11-29 | MIA @ CLE | Spread | MIA -1.5 | -1.5 | +1.5 | ▼ en contra | -3.00 | — | 74 | ✅ W | +0.94 |
| 2026-11-29 | MIA @ CLE | Total | Under 239.5 | 239.5 | 241.5 | ▼ en contra | -2.00 | — | 55 | ❌ L | -1.00 |
| 2026-11-27 | DEN @ UTAH | ML | UTAH ML | 20.8% | 22.8% | ▲ a favor | +1.93 | — | 4 | ❌ L | -1.00 |
| 2026-11-27 | DEN @ UTAH | Spread | UTAH +9.5 | +9.5 | +9.5 | = sin mov. | +0.00 | OFF_MARKET | 36 | ❌ L | -1.00 |
| 2026-11-27 | DEN @ UTAH | Total | Under 228.5 | 228.5 | 232.5 | ▼ en contra | -4.00 | — | 33 | ✅ W | +0.88 |
| 2026-11-27 | GS @ POR | ML | GS ML | 23.3% | 28.2% | ▲ a favor | +4.85 | — | 9 | ❌ L | -1.00 |
| 2026-11-27 | GS @ POR | Spread | POR -9.5 | -9.5 | -7.5 | ▼ en contra | -2.00 | RLM | 77 | ✅ W | +0.94 |
| 2026-11-27 | GS @ POR | Total | Over 220.5 | 220.5 | 217.5 | ▼ en contra | -3.00 | RLM | 84 | ❌ L | -1.00 |
| 2026-11-27 | LAL @ SA | ML | SA ML | 65.7% | — | … pendiente | — | RLM | 68 | ✅ W | +0.46 |
| 2026-11-27 | LAL @ SA | Spread | SA -5.5 | -5.5 | -6.5 | ▲ a favor | +1.00 | OFF_MARKET | 35 | ❌ L | -1.00 |
| 2026-11-27 | LAL @ SA | Total | Under 225.5 | 225.5 | 226.5 | ▼ en contra | -1.00 | RLM | 14 | ✅ W | +0.88 |
| 2026-11-27 | NO @ LAC | ML | LAC ML | 58.8% | 55.1% | ▼ en contra | -3.65 | GRADUAL,RLM | 72 | ❌ L | -1.00 |
| 2026-11-27 | NO @ LAC | Spread | LAC -3.5 | -3.5 | -2.5 | ▼ en contra | -1.00 | RLM | 65 | ❌ L | -1.00 |
| 2026-11-27 | NO @ LAC | Total | Under 231.5 | 231.5 | 229.5 | ▲ a favor | +2.00 | — | 46 | ✅ W | +0.91 |
| 2026-11-27 | DAL @ PHX | ML | DAL ML | 44.7% | 41.7% | ▼ en contra | -2.96 | — | 56 | ✅ W | +1.15 |
| 2026-11-27 | DAL @ PHX | Spread | DAL +2.5 | +2.5 | +3.5 | ▼ en contra | -1.00 | OFF_MARKET,RLM | 62 | ✅ W | +0.91 |
| 2026-11-27 | DAL @ PHX | Total | Under 227.5 | 227.5 | 225.5 | ▲ a favor | +2.00 | RLM | 35 | ✅ W | +0.88 |
| 2026-11-27 | MEM @ MIN | ML | MIN ML | 59.3% | 58.3% | ▼ en contra | -1.04 | — | 74 | ❌ L | -1.00 |
| 2026-11-27 | MEM @ MIN | Spread | MIN -3.5 | -3.5 | -2.5 | ▼ en contra | -1.00 | — | 49 | ❌ L | -1.00 |
| 2026-11-27 | MEM @ MIN | Total | Over 221.5 | 221.5 | 220.5 | ▼ en contra | -1.00 | RLM | 81 | ✅ W | +0.94 |
| 2026-11-27 | ATL @ BOS | ML | ATL ML | 22.3% | 24.0% | ▲ a favor | +1.73 | — | 12 | ✅ W | +3.31 |
| 2026-11-27 | ATL @ BOS | Spread | ATL +9.5 | +9.5 | +8.5 | ▲ a favor | +1.00 | OFF_MARKET | 56 | ✅ W | +0.91 |
| 2026-11-27 | ATL @ BOS | Total | Under 221.5 | 221.5 | 223.5 | ▼ en contra | -2.00 | GRADUAL | 27 | ✅ W | +0.91 |
| 2026-11-27 | BKN @ TOR | ML | BKN ML | 26.1% | 24.2% | ▼ en contra | -1.91 | — | 7 | ❌ L | -1.00 |
| 2026-11-27 | BKN @ TOR | Spread | BKN +7.5 | +7.5 | +9.5 | ▼ en contra | -2.00 | OFF_MARKET | 37 | ❌ L | -1.00 |
| 2026-11-27 | BKN @ TOR | Total | Over 219.5 | 219.5 | 218.5 | ▼ en contra | -1.00 | RLM | 78 | ✅ W | +0.87 |
| 2026-11-27 | MIL @ DET | ML | MIL ML | 22.8% | 21.3% | ▼ en contra | -1.46 | RLM | 6 | ❌ L | -1.00 |
| 2026-11-27 | MIL @ DET | Spread | MIL +9.5 | +9.5 | +9.5 | = sin mov. | -0.00 | RLM | 40 | ❌ L | -1.00 |
| 2026-11-27 | MIL @ DET | Total | Under 219.5 | 219.5 | 219.5 | = sin mov. | -0.00 | RLM | 21 | ✅ W | +0.94 |
| 2026-11-27 | PHI @ IND | ML | IND ML | 41.7% | 39.6% | ▼ en contra | -2.08 | RLM | 8 | ❌ L | -1.00 |
| 2026-11-27 | PHI @ IND | Spread | IND +2.5 | +2.5 | +3.5 | ▼ en contra | -1.00 | OFF_MARKET | 16 | ❌ L | -1.00 |
| 2026-11-27 | PHI @ IND | Total | Over 232.5 | 232.5 | 228.5 | ▼ en contra | -4.00 | OFF_MARKET,RLM | 69 | ❌ L | -1.00 |
| 2026-11-27 | MIA @ NY | ML | NY ML | 60.0% | 58.3% | ▼ en contra | -1.66 | RLM | 72 | ❌ L | -1.00 |
| 2026-11-27 | MIA @ NY | Spread | NY -3.5 | -3.5 | -2.5 | ▼ en contra | -1.00 | OFF_MARKET | 52 | ❌ L | -1.00 |
| 2026-11-27 | MIA @ NY | Total | Over 222.5 | 222.5 | 221.5 | ▼ en contra | -1.00 | RLM | 80 | ❌ L | -1.00 |
| 2026-11-25 | SA @ POR | ML | POR ML | 42.8% | 40.7% | ▼ en contra | -2.13 | — | 18 | ✅ W | +1.24 |
| 2026-11-25 | SA @ POR | Spread | POR +2.5 | +2.5 | +3.5 | ▼ en contra | -1.00 | OFF_MARKET,RLM | 36 | ✅ W | +0.94 |
| 2026-11-25 | SA @ POR | Total | Under 225.5 | 225.5 | 224.5 | ▲ a favor | +1.00 | RLM | 21 | ❌ L | -1.00 |
| 2026-11-25 | SAC @ GS | ML | SAC ML | 32.1% | 26.6% | ▼ en contra | -5.52 | — | 17 | ❌ L | -1.00 |
| 2026-11-25 | SAC @ GS | Spread | GS -5.5 | -5.5 | -8.5 | ▲ a favor | +3.00 | — | 45 | ✅ W | +0.87 |
| 2026-11-25 | SAC @ GS | Total | Under 217.5 | 217.5 | 216.5 | ▲ a favor | +1.00 | RLM | 26 | ❌ L | -1.00 |
| 2026-11-25 | PHX @ HOU | ML | PHX ML | 22.9% | 23.3% | = sin mov. | +0.40 | — | 9 | ❌ L | -1.00 |
| 2026-11-25 | PHX @ HOU | Spread | HOU -9.5 | -9.5 | -9.5 | = sin mov. | +0.00 | — | 42 | ✅ W | +0.95 |
| 2026-11-25 | PHX @ HOU | Total | Over 223.5 | 223.5 | 222.5 | ▼ en contra | -1.00 | RLM | 84 | ❌ L | -1.00 |
| 2026-11-25 | BKN @ MIL | ML | MIL ML | 50.6% | 51.8% | ▲ a favor | +1.21 | — | 69 | ❌ L | -1.00 |
| 2026-11-25 | BKN @ MIL | Spread | BKN +1.5 | +1.5 | +1.5 | = sin mov. | -0.00 | — | 20 | ✅ W | +0.85 |
| 2026-11-25 | BKN @ MIL | Total | Over 233.5 | 233.5 | 234.5 | ▲ a favor | +1.00 | — | 59 | ❌ L | -1.00 |
| 2026-11-25 | LAC @ MEM | ML | LAC ML | 31.5% | 30.0% | ▼ en contra | -1.48 | — | 13 | ❌ L | -1.00 |
| 2026-11-25 | LAC @ MEM | Spread | MEM -6.5 | -6.5 | -7.5 | ▲ a favor | +1.00 | OFF_MARKET | 68 | ✅ W | +0.91 |
| 2026-11-25 | LAC @ MEM | Total | Over 229.5 | 229.5 | 227.5 | ▼ en contra | -2.00 | RLM | 77 | ❌ L | -1.00 |
| 2026-11-25 | CLE @ NY | ML | CLE ML | 41.7% | 45.7% | ▲ a favor | +4.02 | RLM | 21 | ❌ L | -1.00 |
| 2026-11-25 | CLE @ NY | Spread | CLE +3.5 | +3.5 | +1.5 | ▲ a favor | +2.00 | RLM | 32 | ❌ L | -1.00 |
| 2026-11-25 | CLE @ NY | Total | Over 218.5 | 218.5 | 216.5 | ▼ en contra | -2.00 | RLM | 82 | ✅ W | +0.95 |
| 2026-11-25 | MIN @ OKC | ML | OKC ML | 52.2% | 54.3% | ▲ a favor | +2.07 | — | 46 | ❌ L | -1.00 |
| 2026-11-25 | MIN @ OKC | Spread | OKC -1.5 | -1.5 | -1.5 | = sin mov. | +0.00 | — | 39 | ❌ L | -1.00 |
| 2026-11-25 | MIN @ OKC | Total | Under 224.5 | 224.5 | 221.5 | ▲ a favor | +3.00 | RLM | 22 | ✅ W | +0.95 |
| 2026-11-25 | CHI @ CHA | ML | CHI ML | 41.7% | 40.0% | ▼ en contra | -1.72 | — | 53 | ✅ W | +1.30 |
| 2026-11-25 | CHI @ CHA | Spread | CHI +3.5 | +3.5 | +3.5 | = sin mov. | -0.00 | — | 68 | ✅ W | +0.87 |
| 2026-11-25 | CHI @ CHA | Total | Over 221.5 | 221.5 | 219.5 | ▼ en contra | -2.00 | RLM | 85 | ❌ L | -1.00 |
| 2026-11-25 | MIA @ PHI | ML | MIA ML | 48.5% | 53.4% | ▲ a favor | +4.91 | RLM | 36 | ❌ L | -1.00 |
| 2026-11-25 | MIA @ PHI | Spread | MIA +1.5 | +1.5 | -1.5 | ▲ a favor | +3.00 | OFF_MARKET | 43 | ❌ L | -1.00 |
| 2026-11-25 | MIA @ PHI | Total | Over 236.5 | 236.5 | 238.5 | ▲ a favor | +2.00 | — | 65 | ❌ L | -1.00 |
| 2026-11-24 | DAL @ DEN | ML | DAL ML | 27.4% | 28.2% | ▲ a favor | +0.79 | RLM | 19 | ✅ W | +2.51 |
| 2026-11-24 | DAL @ DEN | Spread | DAL +8.5 | +8.5 | — | … pendiente | — | — | 64 | ✅ W | +0.89 |
| 2026-11-24 | DAL @ DEN | Total | Under 234.5 | 234.5 | — | … pendiente | — | RLM | 34 | ✅ W | +0.91 |
| 2026-11-24 | BOS @ WSH | ML | WSH ML | 21.3% | — | … pendiente | — | — | 22 | ❌ L | -1.00 |
| 2026-11-24 | BOS @ WSH | Spread | WSH +10.5 | +10.5 | — | … pendiente | — | — | 68 | ❌ L | -1.00 |
| 2026-11-24 | BOS @ WSH | Total | Over 218.5 | 218.5 | — | … pendiente | — | — | 84 | ✅ W | +0.93 |
| 2026-11-24 | DET @ ORL | ML | DET ML | 56.3% | — | … pendiente | — | — | 70 | ✅ W | +0.70 |
| 2026-11-24 | DET @ ORL | Spread | DET -2.5 | -2.5 | — | … pendiente | — | — | 61 | ✅ W | +0.92 |
| 2026-11-24 | DET @ ORL | Total | Over 213.5 | 213.5 | — | … pendiente | — | — | 81 | ❌ L | -1.00 |
| 2026-11-23 | SA @ SAC | ML | SAC ML | 20.4% | 27.5% | ▲ a favor | +7.12 | GRADUAL,INFO,RLM | 5 | ❌ L | -1.00 |
| 2026-11-23 | SA @ SAC | Spread | SA -10.5 | -10.5 | -8.5 | ▼ en contra | -2.00 | INFO,OFF_MARKET,RLM | 68 | ✅ W | +0.87 |
| 2026-11-23 | SA @ SAC | Total | Under 223.5 | 223.5 | 222.5 | ▲ a favor | +1.00 | RLM,STEAM | 35 | ❌ L | -1.00 |
| 2026-11-23 | UTAH @ LAL | ML | UTAH ML | 14.6% | 15.2% | ▲ a favor | +0.65 | — | 4 | ❌ L | -1.00 |
| 2026-11-23 | UTAH @ LAL | Spread | UTAH +13.5 | +13.5 | +13.5 | = sin mov. | -0.00 | OFF_MARKET | 83 | ❌ L | -1.00 |
| 2026-11-23 | UTAH @ LAL | Total | Over 224.5 | 224.5 | 224.5 | = sin mov. | +0.00 | RLM | 63 | ❌ L | -1.00 |
| 2026-11-23 | LAC @ HOU | ML | LAC ML | 16.8% | 15.9% | ▼ en contra | -0.92 | — | 4 | ❌ L | -1.00 |
| 2026-11-23 | LAC @ HOU | Spread | LAC +12.5 | +12.5 | +13.5 | ▼ en contra | -1.00 | OFF_MARKET,RLM,STEAM | 49 | ✅ W | +0.91 |
| 2026-11-23 | LAC @ HOU | Total | Over 223.5 | 223.5 | 222.5 | ▼ en contra | -1.00 | RLM | 67 | ❌ L | -1.00 |
| 2026-11-23 | CLE @ CHI | ML | CHI ML | 26.0% | 25.2% | ▼ en contra | -0.81 | — | 9 | ✅ W | +2.70 |
| 2026-11-23 | CLE @ CHI | Spread | CHI +8.5 | +8.5 | +8.5 | = sin mov. | +0.00 | — | 30 | ✅ W | +0.91 |
| 2026-11-23 | CLE @ CHI | Total | Over 241.5 | 241.5 | 240.5 | ▼ en contra | -1.00 | RLM | 67 | ❌ L | -1.00 |
| 2026-11-23 | PHX @ NO | ML | PHX ML | 58.4% | — | … pendiente | — | — | 90 | ✅ W | +0.65 |
| 2026-11-23 | PHX @ NO | Spread | PHX -3.5 | -3.5 | — | … pendiente | — | OFF_MARKET | 88 | ✅ W | +0.95 |
| 2026-11-23 | PHX @ NO | Total | Under 233.5 | 233.5 | 232.5 | ▲ a favor | +1.00 | RLM | 49 | ❌ L | -1.00 |
| 2026-11-23 | BKN @ MIN | ML | BKN ML | 17.3% | 19.4% | ▲ a favor | +2.07 | RLM | 5 | ❌ L | -1.00 |
| 2026-11-23 | BKN @ MIN | Spread | MIN -11.5 | -11.5 | -10.5 | ▼ en contra | -1.00 | OFF_MARKET,RLM,STEAM | 79 | ✅ W | +0.95 |
| 2026-11-23 | BKN @ MIN | Total | Under 223.5 | 223.5 | 222.5 | ▲ a favor | +1.00 | GRADUAL | 88 | ❌ L | -1.00 |
| 2026-11-23 | MIL @ TOR | ML | MIL ML | 20.9% | 21.4% | ▲ a favor | +0.56 | — | 7 | ✅ W | +3.60 |
| 2026-11-23 | MIL @ TOR | Spread | MIL +10.5 | +10.5 | — | … pendiente | — | RLM | 40 | ✅ W | +0.88 |
| 2026-11-23 | MIL @ TOR | Total | Over 222.5 | 222.5 | — | … pendiente | — | — | 36 | ✅ W | +0.91 |
| 2026-11-23 | OKC @ IND | ML | OKC ML | 63.1% | 63.1% | = sin mov. | -0.00 | STEAM | 82 | ❌ L | -1.00 |
| 2026-11-23 | OKC @ IND | Spread | OKC -4.5 | -4.5 | -4.5 | = sin mov. | -0.00 | INFO,OFF_MARKET,RLM,STEAM | 81 | ❌ L | -1.00 |
| 2026-11-23 | OKC @ IND | Total | Over 221.5 | 221.5 | 226.5 | ▲ a favor | +5.00 | INFO,RLM | 35 | ✅ W | +0.89 |
| 2026-11-23 | MEM @ CHA | ML | MEM ML | 57.3% | 57.3% | = sin mov. | -0.00 | — | 88 | ✅ W | +0.68 |
| 2026-11-23 | MEM @ CHA | Spread | MEM -2.5 | -2.5 | -2.5 | = sin mov. | -0.00 | — | 86 | ✅ W | +0.89 |
| 2026-11-23 | MEM @ CHA | Total | Over 213.5 | 213.5 | 213.5 | = sin mov. | +0.00 | GRADUAL,OFF_MARKET,RLM | 36 | ✅ W | +0.88 |
| 2026-11-23 | POR @ PHI | ML | POR ML | 45.7% | 50.2% | ▲ a favor | +4.49 | INFO,RLM | 10 | ✅ W | +1.10 |
| 2026-11-23 | POR @ PHI | Spread | POR +2.5 | +2.5 | -1.5 | ▲ a favor | +4.00 | INFO,OFF_MARKET,RLM | 39 | ✅ W | +0.88 |
| 2026-11-23 | POR @ PHI | Total | Under 231.5 | 231.5 | 230.5 | ▲ a favor | +1.00 | RLM | 60 | ❌ L | -1.00 |
| 2026-11-22 | BOS @ GS | ML | GS ML | 26.6% | 26.0% | ▼ en contra | -0.64 | RLM | 7 | ✅ W | +2.61 |
| 2026-11-22 | BOS @ GS | Spread | GS +7.5 | +7.5 | +8.5 | ▼ en contra | -1.00 | STEAM | 44 | ✅ W | +0.94 |
| 2026-11-22 | BOS @ GS | Total | Over 210.5 | 210.5 | 211.5 | ▲ a favor | +1.00 | — | 68 | ❌ L | -1.00 |
| 2026-11-22 | IND @ NY | ML | IND ML | 28.2% | 32.5% | ▲ a favor | +4.21 | RLM,STEAM | 5 | ❌ L | -1.00 |
| 2026-11-22 | IND @ NY | Spread | IND +7.5 | +7.5 | +6.5 | ▲ a favor | +1.00 | INFO | 52 | ✅ W | +0.91 |
| 2026-11-22 | IND @ NY | Total | Over 213.5 | 213.5 | 214.5 | ▲ a favor | +1.00 | — | 45 | ✅ W | +0.95 |
| 2026-11-22 | DAL @ UTAH | ML | DAL ML | 55.1% | — | … pendiente | — | — | 83 | ✅ W | +0.74 |
| 2026-11-22 | DAL @ UTAH | Spread | DAL -2.5 | -2.5 | — | … pendiente | — | — | 75 | ❌ L | -1.00 |
| 2026-11-22 | DAL @ UTAH | Total | Over 225.5 | 225.5 | 225.5 | = sin mov. | +0.00 | — | 31 | ✅ W | +0.93 |
| 2026-11-22 | DEN @ CHI | ML | CHI ML | 22.4% | — | … pendiente | — | — | 7 | ❌ L | -1.00 |
| 2026-11-22 | DEN @ CHI | Spread | CHI +10.5 | +10.5 | +9.5 | ▲ a favor | +1.00 | STEAM | 38 | ✅ W | +0.85 |
| 2026-11-22 | DEN @ CHI | Total | Under 237.5 | 237.5 | 237.5 | = sin mov. | -0.00 | — | 60 | ❌ L | -1.00 |
| 2026-11-22 | ORL @ WSH | ML | WSH ML | 36.4% | — | … pendiente | — | — | 23 | ✅ W | +1.64 |
| 2026-11-22 | ORL @ WSH | Spread | WSH +4.5 | +4.5 | — | … pendiente | — | — | 69 | ✅ W | +0.93 |
| 2026-11-22 | ORL @ WSH | Total | Over 219.5 | 219.5 | 220.5 | ▲ a favor | +1.00 | — | 38 | ❌ L | -1.00 |
| 2026-11-21 | BOS @ SAC | ML | SAC ML | 14.7% | 17.4% | ▲ a favor | +2.66 | INFO | 7 | ✅ W | +5.54 |
| 2026-11-21 | BOS @ SAC | Spread | SAC +13.5 | +13.5 | +12.5 | ▲ a favor | +1.00 | INFO,RLM,STEAM | 39 | ✅ W | +0.88 |
| 2026-11-21 | BOS @ SAC | Total | Over 217.5 | 217.5 | 217.5 | = sin mov. | +0.00 | RLM,STEAM | 65 | ❌ L | -1.00 |
| 2026-11-21 | LAC @ DAL | ML | LAC ML | 34.3% | 36.9% | ▲ a favor | +2.66 | — | 12 | ❌ L | -1.00 |
| 2026-11-21 | LAC @ DAL | Spread | LAC +5.5 | +5.5 | +4.5 | ▲ a favor | +1.00 | RLM,STEAM | 44 | ❌ L | -1.00 |
| 2026-11-21 | LAC @ DAL | Total | Over 230.5 | 230.5 | 230.5 | = sin mov. | +0.00 | — | 52 | ❌ L | -1.00 |
| 2026-11-21 | MEM @ MIN | ML | MEM ML | 32.5% | 34.2% | ▲ a favor | +1.72 | — | 21 | ❌ L | -1.00 |
| 2026-11-21 | MEM @ MIN | Spread | MIN -6.5 | -6.5 | -5.5 | ▼ en contra | -1.00 | STEAM | 49 | ✅ W | +0.93 |
| 2026-11-21 | MEM @ MIN | Total | Under 228.5 | 228.5 | 226.5 | ▲ a favor | +2.00 | — | 63 | ✅ W | +0.94 |
| 2026-11-21 | NO @ SA | ML | NO ML | 9.6% | 9.2% | = sin mov. | -0.37 | — | 6 | ❌ L | -1.00 |
| 2026-11-21 | NO @ SA | Spread | NO +18.5 | +18.5 | +19.5 | ▼ en contra | -1.00 | INFO,RLM | 71 | ❌ L | -1.00 |
| 2026-11-21 | NO @ SA | Total | Over 228.5 | 228.5 | 226.5 | ▼ en contra | -2.00 | INFO | 50 | ❌ L | -1.00 |
| 2026-11-21 | POR @ NY | ML | POR ML | 40.7% | 52.5% | ▲ a favor | +11.80 | INFO,RLM | 20 | ❌ L | -1.00 |
| 2026-11-21 | POR @ NY | Spread | POR +3.5 | +3.5 | -1.5 | ▲ a favor | +5.00 | INFO,RLM,STEAM | 37 | ✅ W | +0.89 |
| 2026-11-21 | POR @ NY | Total | Under 215.5 | 215.5 | 213.5 | ▲ a favor | +2.00 | INFO,RLM | 33 | ✅ W | +0.93 |
| 2026-11-21 | MIL @ PHI | ML | MIL ML | 18.8% | 17.3% | ▼ en contra | -1.50 | RLM | 4 | ❌ L | -1.00 |
| 2026-11-21 | MIL @ PHI | Spread | MIL +11.5 | +11.5 | +11.5 | = sin mov. | -0.00 | RLM,STEAM | 38 | ✅ W | +0.85 |
| 2026-11-21 | MIL @ PHI | Total | Over 228.5 | 228.5 | 231.5 | ▲ a favor | +3.00 | STEAM | 64 | ✅ W | +0.88 |
| 2026-11-20 | HOU @ DEN | ML | HOU ML | 47.7% | 52.7% | ▲ a favor | +5.03 | STEAM | 45 | ❌ L | -1.00 |
| 2026-11-20 | HOU @ DEN | Spread | HOU +1.5 | +1.5 | -1.5 | ▲ a favor | +3.00 | INFO,RLM | 60 | ❌ L | -1.00 |
| 2026-11-20 | HOU @ DEN | Total | Over 226.5 | 226.5 | 227.5 | ▲ a favor | +1.00 | RLM | 44 | ✅ W | +0.93 |
| 2026-11-20 | SAC @ LAL | ML | SAC ML | 13.2% | 14.1% | ▲ a favor | +0.97 | RLM | 3 | ❌ L | -1.00 |
| 2026-11-20 | SAC @ LAL | Spread | LAL -14.5 | -14.5 | -14.5 | = sin mov. | +0.00 | — | 65 | ❌ L | -1.00 |
| 2026-11-20 | SAC @ LAL | Total | Over 228.5 | 228.5 | 229.5 | ▲ a favor | +1.00 | — | 72 | ❌ L | -1.00 |
| 2026-11-20 | PHX @ UTAH | ML | PHX ML | 62.2% | 63.1% | ▲ a favor | +0.89 | — | 86 | ✅ W | +0.54 |
| 2026-11-20 | PHX @ UTAH | Spread | PHX -4.5 | -4.5 | -4.5 | = sin mov. | -0.00 | — | 73 | ✅ W | +0.91 |
| 2026-11-20 | PHX @ UTAH | Total | Over 224.5 | 224.5 | 226.5 | ▲ a favor | +2.00 | — | 34 | ❌ L | -1.00 |
| 2026-11-20 | NO @ OKC | ML | OKC ML | 82.3% | 79.5% | ▼ en contra | -2.83 | — | 96 | ✅ W | +0.17 |
| 2026-11-20 | NO @ OKC | Spread | OKC -11.5 | -11.5 | -11.5 | = sin mov. | +0.00 | — | 49 | ❌ L | -1.00 |
| 2026-11-20 | NO @ OKC | Total | Over 228.5 | 228.5 | 229.5 | ▲ a favor | +1.00 | RLM,STEAM | 37 | ✅ W | +0.87 |
| 2026-11-20 | WSH @ CHI | ML | CHI ML | 56.3% | 54.3% | ▼ en contra | -2.07 | — | 62 | ❌ L | -1.00 |
| 2026-11-20 | WSH @ CHI | Spread | CHI -2.5 | -2.5 | -1.5 | ▼ en contra | -1.00 | RLM,STEAM | 54 | ❌ L | -1.00 |
| 2026-11-20 | WSH @ CHI | Total | Over 239.5 | 239.5 | 237.5 | ▼ en contra | -2.00 | GRADUAL | 35 | ❌ L | -1.00 |
| 2026-11-20 | IND @ CLE | ML | IND ML | 33.0% | 31.9% | ▼ en contra | -1.13 | — | 8 | ❌ L | -1.00 |
| 2026-11-20 | IND @ CLE | Spread | CLE -5.5 | -5.5 | -6.5 | ▲ a favor | +1.00 | STEAM | 72 | ✅ W | +0.85 |
| 2026-11-20 | IND @ CLE | Total | Over 232.5 | 232.5 | 235.5 | ▲ a favor | +3.00 | RLM | 24 | ✅ W | +0.88 |
| 2026-11-20 | ORL @ BKN | ML | BKN ML | 33.0% | 31.4% | ▼ en contra | -1.61 | GRADUAL | 7 | ❌ L | -1.00 |
| 2026-11-20 | ORL @ BKN | Spread | BKN +5.5 | +5.5 | +6.5 | ▼ en contra | -1.00 | STEAM | 28 | ✅ W | +0.91 |
| 2026-11-20 | ORL @ BKN | Total | Over 223.5 | 223.5 | 224.5 | ▲ a favor | +1.00 | — | 45 | ✅ W | +0.93 |
| 2026-11-20 | TOR @ DET | ML | DET ML | 69.7% | 70.6% | ▲ a favor | +0.92 | — | 93 | ❌ L | -1.00 |
| 2026-11-20 | TOR @ DET | Spread | DET -6.5 | -6.5 | -6.5 | = sin mov. | +0.00 | RLM | 58 | ❌ L | -1.00 |
| 2026-11-20 | TOR @ DET | Total | Over 216.5 | 216.5 | 215.5 | ▼ en contra | -1.00 | — | 41 | ❌ L | -1.00 |
| 2026-11-20 | CHA @ ATL | ML | CHA ML | 32.5% | 30.3% | ▼ en contra | -2.14 | GRADUAL | 8 | ❌ L | -1.00 |
| 2026-11-20 | CHA @ ATL | Spread | CHA +6.5 | +6.5 | +7.5 | ▼ en contra | -1.00 | STEAM | 22 | ❌ L | -1.00 |
| 2026-11-20 | CHA @ ATL | Total | Over 218.5 | 218.5 | 218.5 | = sin mov. | +0.00 | — | 34 | ❌ L | -1.00 |
| 2026-11-19 | GS @ MEM | ML | GS ML | 34.3% | 35.4% | ▲ a favor | +1.16 | RLM | 14 | ❌ L | -1.00 |
| 2026-11-19 | GS @ MEM | Spread | MEM -5.5 | -5.5 | -5.5 | = sin mov. | +0.00 | STEAM | 79 | ✅ W | +0.90 |
| 2026-11-19 | GS @ MEM | Total | Over 224.5 | 224.5 | 225.5 | ▲ a favor | +1.00 | — | 74 | ❌ L | -1.00 |
| 2026-11-19 | LAC @ SA | ML | LAC ML | 12.5% | 12.6% | = sin mov. | +0.16 | — | 8 | ❌ L | -1.00 |
| 2026-11-19 | LAC @ SA | Spread | LAC +15.5 | +15.5 | +15.5 | = sin mov. | -0.00 | — | 41 | ✅ W | +0.91 |
| 2026-11-19 | LAC @ SA | Total | Over 224.5 | 224.5 | 224.5 | = sin mov. | +0.00 | — | 78 | ✅ W | +0.88 |
| 2026-11-19 | NY @ MIN | ML | NY ML | 51.0% | 51.0% | = sin mov. | -0.00 | RLM | 59 | ✅ W | +0.88 |
| 2026-11-19 | NY @ MIN | Spread | NY -1.5 | -1.5 | -1.5 | = sin mov. | -0.00 | — | 61 | ✅ W | +0.98 |
| 2026-11-19 | NY @ MIN | Total | Under 216.5 | 216.5 | 216.5 | = sin mov. | -0.00 | — | 19 | ✅ W | +0.91 |
| 2026-11-19 | POR @ MIL | ML | MIL ML | 20.1% | 24.0% | ▲ a favor | +3.86 | INFO | 9 | ❌ L | -1.00 |
| 2026-11-19 | POR @ MIL | Spread | MIL +11.5 | +11.5 | +9.5 | ▲ a favor | +2.00 | INFO,STEAM | 32 | ✅ W | +0.85 |
| 2026-11-19 | POR @ MIL | Total | Under 230.5 | 230.5 | 230.5 | = sin mov. | -0.00 | INFO,STEAM | 35 | ❌ L | -1.00 |
| 2026-11-18 | PHX @ SAC | ML | PHX ML | 69.1% | 70.1% | ▲ a favor | +0.94 | — | 95 | ✅ W | +0.39 |
| 2026-11-18 | PHX @ SAC | Spread | PHX -7.5 | -7.5 | -7.5 | = sin mov. | -0.00 | STEAM | 75 | ✅ W | +0.95 |
| 2026-11-18 | PHX @ SAC | Total | Over 226.5 | 226.5 | 226.5 | = sin mov. | +0.00 | — | 63 | ✅ W | +0.87 |
| 2026-11-18 | UTAH @ LAL | ML | UTAH ML | 21.8% | 18.8% | ▼ en contra | -2.99 | INFO | 3 | ✅ W | +3.41 |
| 2026-11-18 | UTAH @ LAL | Spread | UTAH +10.5 | +10.5 | +11.5 | ▼ en contra | -1.00 | INFO,RLM,STEAM | 32 | ✅ W | +0.85 |
| 2026-11-18 | UTAH @ LAL | Total | Over 228.5 | 228.5 | 229.5 | ▲ a favor | +1.00 | INFO | 75 | ❌ L | -1.00 |
| 2026-11-18 | GS @ DAL | ML | GS ML | 36.3% | 36.3% | = sin mov. | -0.00 | — | 13 | ❌ L | -1.00 |
| 2026-11-18 | GS @ DAL | Spread | GS +4.5 | +4.5 | +4.5 | = sin mov. | -0.00 | — | 35 | ❌ L | -1.00 |
| 2026-11-18 | GS @ DAL | Total | Under 225.5 | 225.5 | 223.5 | ▲ a favor | +2.00 | INFO | 34 | ✅ W | +0.89 |
| 2026-11-18 | BOS @ DEN | ML | DEN ML | 43.7% | 44.7% | ▲ a favor | +1.01 | — | 20 | ✅ W | +1.20 |
| 2026-11-18 | BOS @ DEN | Spread | BOS -2.5 | -2.5 | -2.5 | = sin mov. | -0.00 | — | 61 | ❌ L | -1.00 |
| 2026-11-18 | BOS @ DEN | Total | Over 219.5 | 219.5 | 218.5 | ▼ en contra | -1.00 | GRADUAL,RLM | 78 | ❌ L | -1.00 |
| 2026-11-18 | ATL @ OKC | ML | OKC ML | 68.5% | 69.7% | ▲ a favor | +1.17 | — | 93 | ❌ L | -1.00 |
| 2026-11-18 | ATL @ OKC | Spread | OKC -6.5 | -6.5 | -6.5 | = sin mov. | +0.00 | RLM,STEAM | 55 | ❌ L | -1.00 |
| 2026-11-18 | ATL @ OKC | Total | Under 228.5 | 228.5 | 228.5 | = sin mov. | -0.00 | — | 36 | ❌ L | -1.00 |
| 2026-11-18 | DET @ NO | ML | NO ML | 30.3% | 36.9% | ▲ a favor | +6.64 | INFO,RLM | 5 | ❌ L | -1.00 |
| 2026-11-18 | DET @ NO | Spread | NO +6.5 | +6.5 | +4.5 | ▲ a favor | +2.00 | INFO,RLM,STEAM | 20 | ❌ L | -1.00 |
| 2026-11-18 | DET @ NO | Total | Over 228.5 | 228.5 | 224.5 | ▼ en contra | -4.00 | INFO,RLM | 76 | ✅ W | +0.95 |
| 2026-11-18 | CHI @ BKN | ML | BKN ML | 57.9% | 53.2% | ▼ en contra | -4.74 | STEAM | 57 | ❌ L | -1.00 |
| 2026-11-18 | CHI @ BKN | Spread | BKN -2.5 | -2.5 | -1.5 | ▼ en contra | -1.00 | STEAM | 35 | ❌ L | -1.00 |
| 2026-11-18 | CHI @ BKN | Total | Under 239.5 | 239.5 | 239.5 | = sin mov. | -0.00 | — | 51 | ❌ L | -1.00 |
| 2026-11-18 | WSH @ TOR | ML | WSH ML | 36.9% | 38.8% | ▲ a favor | +1.89 | RLM,STEAM | 13 | ✅ W | +1.60 |
| 2026-11-18 | WSH @ TOR | Spread | WSH +4.5 | +4.5 | +4.5 | = sin mov. | -0.00 | RLM,STEAM | 37 | ✅ W | +0.91 |
| 2026-11-18 | WSH @ TOR | Total | Over 225.5 | 225.5 | 224.5 | ▼ en contra | -1.00 | RLM | 74 | ❌ L | -1.00 |
| 2026-11-18 | HOU @ IND | ML | HOU ML | 72.3% | 73.5% | ▲ a favor | +1.17 | — | 94 | ✅ W | +0.33 |
| 2026-11-18 | HOU @ IND | Spread | HOU -7.5 | -7.5 | -8.5 | ▲ a favor | +1.00 | INFO,STEAM | 66 | ✅ W | +0.89 |
| 2026-11-18 | HOU @ IND | Total | Over 225.5 | 225.5 | 224.5 | ▼ en contra | -1.00 | — | 84 | ❌ L | -1.00 |
| 2026-11-18 | MEM @ CLE | ML | MEM ML | 36.4% | 37.7% | ▲ a favor | +1.27 | RLM | 14 | ✅ W | +1.64 |
| 2026-11-18 | MEM @ CLE | Spread | MEM +4.5 | +4.5 | +4.5 | = sin mov. | -0.00 | — | 41 | ✅ W | +0.96 |
| 2026-11-18 | MEM @ CLE | Total | Over 237.5 | 237.5 | 239.5 | ▲ a favor | +2.00 | — | 65 | ✅ W | +0.91 |
| 2026-11-18 | MIL @ MIA | ML | MIA ML | 83.6% | 84.1% | = sin mov. | +0.46 | — | 97 | ✅ W | +0.15 |
| 2026-11-18 | MIL @ MIA | Spread | MIA -11.5 | -11.5 | -12.5 | ▲ a favor | +1.00 | STEAM | 81 | ❌ L | -1.00 |
| 2026-11-18 | MIL @ MIA | Total | Over 236.5 | 236.5 | 235.5 | ▼ en contra | -1.00 | — | 45 | ✅ W | +0.87 |
| 2026-11-18 | PHI @ ORL | ML | ORL ML | 49.1% | 61.0% | ▲ a favor | +11.85 | GRADUAL,INFO,RLM | 14 | ❌ L | -1.00 |
| 2026-11-18 | PHI @ ORL | Spread | ORL +1.5 | +1.5 | -4.5 | ▲ a favor | +6.00 | INFO,RLM | 20 | ❌ L | -1.00 |
| 2026-11-18 | PHI @ ORL | Total | Over 222.5 | 222.5 | 218.5 | ▼ en contra | -4.00 | GRADUAL,RLM | 70 | ✅ W | +0.95 |
| 2026-11-17 | CHA @ LAL | ML | CHA ML | 28.6% | 28.6% | = sin mov. | -0.00 | RLM | 3 | ❌ L | -1.00 |
| 2026-11-17 | CHA @ LAL | Spread | CHA +7.5 | +7.5 | +7.5 | = sin mov. | -0.00 | RLM,STEAM | 15 | ✅ W | +0.83 |
| 2026-11-17 | CHA @ LAL | Total | Over 221.5 | 221.5 | 221.5 | = sin mov. | +0.00 | INFO,STEAM | 91 | ✅ W | +0.95 |
| 2026-11-17 | UTAH @ LAC | ML | LAC ML | 67.7% | 66.9% | ▼ en contra | -0.78 | — | 91 | ❌ L | -1.00 |
| 2026-11-17 | UTAH @ LAC | Spread | LAC -6.5 | -6.5 | -5.5 | ▼ en contra | -1.00 | STEAM | 71 | ❌ L | -1.00 |
| 2026-11-17 | UTAH @ LAC | Total | Over 225.5 | 225.5 | 227.5 | ▲ a favor | +2.00 | — | 78 | ✅ W | +0.95 |
| 2026-11-17 | DET @ SA | ML | SA ML | 77.7% | 78.2% | ▲ a favor | +0.52 | — | 93 | ❌ L | -1.00 |
| 2026-11-17 | DET @ SA | Spread | SA -9.5 | -9.5 | -9.5 | = sin mov. | +0.00 | — | 63 | ❌ L | -1.00 |
| 2026-11-17 | DET @ SA | Total | Over 223.5 | 223.5 | 221.5 | ▼ en contra | -2.00 | — | 91 | ❌ L | -1.00 |
| 2026-11-17 | POR @ MIN | ML | MIN ML | 54.3% | 61.6% | ▲ a favor | +7.32 | STEAM | 72 | ✅ W | +0.77 |
| 2026-11-17 | POR @ MIN | Spread | MIN -1.5 | -1.5 | -4.5 | ▲ a favor | +3.00 | INFO,STEAM | 58 | ❌ L | -1.00 |
| 2026-11-17 | POR @ MIN | Total | Under 228.5 | 228.5 | 225.5 | ▲ a favor | +3.00 | INFO,RLM | 28 | ✅ W | +0.88 |
| 2026-11-17 | NY @ TOR | ML | TOR ML | 43.7% | 44.9% | ▲ a favor | +1.21 | INFO,RLM,STEAM | 14 | ❌ L | -1.00 |
| 2026-11-17 | NY @ TOR | Spread | TOR +2.5 | +2.5 | +2.5 | = sin mov. | +0.00 | INFO,STEAM | 33 | ❌ L | -1.00 |
| 2026-11-17 | NY @ TOR | Total | Over 214.5 | 214.5 | 215.5 | ▲ a favor | +1.00 | — | 89 | ❌ L | -1.00 |
| 2026-11-16 | PHX @ DEN | ML | PHX ML | 22.9% | 22.2% | ▼ en contra | -0.68 | — | 4 | ✅ W | +3.20 |
| 2026-11-16 | PHX @ DEN | Spread | PHX +9.5 | +9.5 | +9.5 | = sin mov. | -0.00 | — | 44 | ✅ W | +0.91 |
| 2026-11-16 | PHX @ DEN | Total | Over 229.5 | 229.5 | 229.5 | = sin mov. | +0.00 | — | 82 | ❌ L | -1.00 |
| 2026-11-16 | GS @ NO | ML | GS ML | 58.4% | 60.4% | ▲ a favor | +1.97 | — | 82 | ❌ L | -1.00 |
| 2026-11-16 | GS @ NO | Spread | GS -3.5 | -3.5 | -3.5 | = sin mov. | -0.00 | — | 68 | ❌ L | -1.00 |
| 2026-11-16 | GS @ NO | Total | Over 223.5 | 223.5 | 223.5 | = sin mov. | +0.00 | — | 84 | ❌ L | -1.00 |
| 2026-11-16 | POR @ MIN | ML | MIN ML | 55.1% | 54.3% | ▼ en contra | -0.87 | RLM | 60 | ✅ W | +0.74 |
| 2026-11-16 | POR @ MIN | Spread | MIN -2.5 | -2.5 | -2.5 | = sin mov. | +0.00 | — | 47 | ✅ W | +0.99 |
| 2026-11-16 | POR @ MIN | Total | Under 227.5 | 227.5 | 227.5 | = sin mov. | -0.00 | — | 17 | ✅ W | +0.88 |
| 2026-11-16 | HOU @ MIA | ML | HOU ML | 57.2% | 52.3% | ▼ en contra | -4.91 | RLM | 65 | ❌ L | -1.00 |
| 2026-11-16 | HOU @ MIA | Spread | HOU -2.5 | -2.5 | -1.5 | ▼ en contra | -1.00 | INFO,STEAM | 55 | ❌ L | -1.00 |
| 2026-11-16 | HOU @ MIA | Total | Over 231.5 | 231.5 | 233.5 | ▲ a favor | +2.00 | — | 85 | ✅ W | +0.89 |
| 2026-11-16 | PHI @ BKN | ML | BKN ML | 34.3% | 33.0% | ▼ en contra | -1.26 | — | 3 | ❌ L | -1.00 |
| 2026-11-16 | PHI @ BKN | Spread | BKN +5.5 | +5.5 | +5.5 | = sin mov. | +0.00 | INFO,RLM,STEAM | 10 | ❌ L | -1.00 |
| 2026-11-16 | PHI @ BKN | Total | Over 226.5 | 226.5 | 227.5 | ▲ a favor | +1.00 | — | 81 | ✅ W | +0.94 |
| 2026-11-16 | CHI @ CLE | ML | CHI ML | 24.9% | 26.5% | ▲ a favor | +1.57 | RLM | 11 | ❌ L | -1.00 |
| 2026-11-16 | CHI @ CLE | Spread | CHI +8.5 | +8.5 | +8.5 | = sin mov. | -0.00 | — | 39 | ❌ L | -1.00 |
| 2026-11-16 | CHI @ CLE | Total | Over 241.5 | 241.5 | 241.5 | = sin mov. | +0.00 | — | 61 | ❌ L | -1.00 |
| 2026-11-16 | MEM @ WSH | ML | WSH ML | 40.7% | 39.5% | ▼ en contra | -1.19 | RLM | 20 | ❌ L | -1.00 |
| 2026-11-16 | MEM @ WSH | Spread | WSH +3.5 | +3.5 | +3.5 | = sin mov. | +0.00 | RLM,STEAM | 41 | ❌ L | -1.00 |
| 2026-11-16 | MEM @ WSH | Total | Over 232.5 | 232.5 | 231.5 | ▼ en contra | -1.00 | — | 78 | ✅ W | +0.94 |
| 2026-11-16 | ORL @ BOS | ML | BOS ML | 75.2% | 75.1% | = sin mov. | -0.07 | RLM | 97 | ❌ L | -1.00 |
| 2026-11-16 | ORL @ BOS | Spread | BOS -8.5 | -8.5 | -8.5 | = sin mov. | +0.00 | STEAM | 85 | ❌ L | -1.00 |
| 2026-11-16 | ORL @ BOS | Total | Over 212.5 | 212.5 | 212.5 | = sin mov. | +0.00 | STEAM | 91 | ✅ W | +0.91 |
| 2026-11-14 | BKN @ MEM | ML | BKN ML | 47.3% | 36.9% | ▼ en contra | -10.32 | INFO,RLM | 14 | ❌ L | -1.00 |
| 2026-11-14 | BKN @ MEM | Spread | BKN +1.5 | +1.5 | +3.5 | ▼ en contra | -2.00 | INFO | 23 | ❌ L | -1.00 |
| 2026-11-14 | BKN @ MEM | Total | Over 227.5 | 227.5 | 223.5 | ▼ en contra | -4.00 | INFO,RLM | 80 | ✅ W | +0.94 |
| 2026-11-14 | CHI @ MIN | ML | MIN ML | 87.9% | 87.9% | = sin mov. | +0.00 | — | 92 | ❌ L | -1.00 |
| 2026-11-14 | CHI @ MIN | Spread | MIN -15.5 | -15.5 | -16.5 | ▲ a favor | +1.00 | INFO | 55 | ❌ L | -1.00 |
| 2026-11-14 | CHI @ MIN | Total | Under 234.5 | 234.5 | 237.5 | ▼ en contra | -3.00 | INFO | 29 | ✅ W | +0.95 |
| 2026-11-14 | DET @ MIA | ML | MIA ML | 39.1% | 39.1% | = sin mov. | +0.00 | — | 27 | ✅ W | +1.46 |
| 2026-11-14 | DET @ MIA | Spread | MIA +4.5 | +4.5 | +4.5 | = sin mov. | +0.00 | STEAM | 49 | ✅ W | +0.86 |
| 2026-11-14 | DET @ MIA | Total | Over 229.5 | 229.5 | 228.5 | ▼ en contra | -1.00 | — | 82 | ✅ W | +0.93 |
| 2026-11-14 | DAL @ CLE | ML | CLE ML | 35.6% | 25.6% | ▼ en contra | -10.01 | INFO | 48 | ✅ W | +1.70 |
| 2026-11-14 | DAL @ CLE | Spread | CLE +4.5 | +4.5 | +8.5 | ▼ en contra | -4.00 | INFO,RLM,STEAM | 59 | ✅ W | +0.94 |
| 2026-11-14 | DAL @ CLE | Total | Over 227.5 | 227.5 | 228.5 | ▲ a favor | +1.00 | RLM | 78 | ✅ W | +0.87 |
| 2026-11-14 | DEN @ NO | ML | NO ML | 16.5% | 17.4% | ▲ a favor | +0.89 | — | 5 | ❌ L | -1.00 |
| 2026-11-14 | DEN @ NO | Spread | DEN -12.5 | -12.5 | -12.5 | = sin mov. | -0.00 | — | 73 | ❌ L | -1.00 |
| 2026-11-14 | DEN @ NO | Total | Over 235.5 | 235.5 | 235.5 | = sin mov. | +0.00 | — | 68 | ❌ L | -1.00 |
| 2026-11-13 | OKC @ LAC | ML | LAC ML | 29.0% | 32.5% | ▲ a favor | +3.43 | INFO,RLM | 3 | ✅ W | +2.31 |
| 2026-11-13 | OKC @ LAC | Spread | LAC +7.5 | +7.5 | +6.5 | ▲ a favor | +1.00 | INFO | 16 | ✅ W | +0.89 |
| 2026-11-13 | OKC @ LAC | Total | Over 222.5 | 222.5 | 221.5 | ▼ en contra | -1.00 | — | 82 | ✅ W | +0.89 |
| 2026-11-13 | POR @ SAC | ML | SAC ML | 20.8% | 20.8% | = sin mov. | +0.00 | — | 3 | ❌ L | -1.00 |
| 2026-11-13 | POR @ SAC | Spread | POR -10.5 | -10.5 | -10.5 | = sin mov. | -0.00 | — | 76 | ✅ W | +0.95 |
| 2026-11-13 | POR @ SAC | Total | Under 228.5 | 228.5 | 229.5 | ▼ en contra | -1.00 | — | 28 | ✅ W | +0.95 |
| 2026-11-13 | GS @ SA | ML | GS ML | 16.4% | 16.0% | = sin mov. | -0.40 | — | 8 | ❌ L | -1.00 |
| 2026-11-13 | GS @ SA | Spread | SA -12.5 | -12.5 | -12.5 | = sin mov. | +0.00 | — | 70 | ✅ W | +0.95 |
| 2026-11-13 | GS @ SA | Total | Over 218.5 | 218.5 | 217.5 | ▼ en contra | -1.00 | GRADUAL,RLM | 89 | ❌ L | -1.00 |
| 2026-11-13 | UTAH @ HOU | ML | UTAH ML | 11.4% | 10.6% | ▼ en contra | -0.87 | — | 2 | ❌ L | -1.00 |
| 2026-11-13 | UTAH @ HOU | Spread | HOU -15.5 | -15.5 | -15.5 | = sin mov. | +0.00 | — | 72 | ❌ L | -1.00 |
| 2026-11-13 | UTAH @ HOU | Total | Over 221.5 | 221.5 | 221.5 | = sin mov. | +0.00 | — | 81 | ✅ W | +0.96 |
| 2026-11-13 | ATL @ CHI | ML | ATL ML | 70.6% | 69.1% | ▼ en contra | -1.49 | — | 92 | ❌ L | -1.00 |
| 2026-11-13 | ATL @ CHI | Spread | ATL -6.5 | -6.5 | -6.5 | = sin mov. | -0.00 | STEAM | 71 | ❌ L | -1.00 |
| 2026-11-13 | ATL @ CHI | Total | Under 245.5 | 245.5 | 246.5 | ▼ en contra | -1.00 | — | 42 | ✅ W | +0.93 |
| 2026-11-13 | CLE @ MIA | ML | CLE ML | 44.9% | 43.7% | ▼ en contra | -1.21 | — | 46 | ❌ L | -1.00 |
| 2026-11-13 | CLE @ MIA | Spread | CLE +2.5 | +2.5 | +2.5 | = sin mov. | -0.00 | — | 51 | ❌ L | -1.00 |
| 2026-11-13 | CLE @ MIA | Total | Over 235.5 | 235.5 | 234.5 | ▼ en contra | -1.00 | INFO,RLM | 69 | ✅ W | +0.91 |
| 2026-11-13 | MEM @ NO | ML | NO ML | 40.7% | 40.7% | = sin mov. | +0.00 | — | 14 | ❌ L | -1.00 |
| 2026-11-13 | MEM @ NO | Spread | NO +3.5 | +3.5 | +3.5 | = sin mov. | +0.00 | — | 27 | ❌ L | -1.00 |
| 2026-11-13 | MEM @ NO | Total | Over 235.5 | 235.5 | 235.5 | = sin mov. | +0.00 | — | 68 | ✅ W | +0.95 |
| 2026-11-13 | MIL @ ORL | ML | MIL ML | 23.3% | 22.3% | ▼ en contra | -1.03 | — | 6 | ❌ L | -1.00 |
| 2026-11-13 | MIL @ ORL | Spread | ORL -9.5 | -9.5 | -9.5 | = sin mov. | +0.00 | — | 59 | ❌ L | -1.00 |
| 2026-11-13 | MIL @ ORL | Total | Over 224.5 | 224.5 | 224.5 | = sin mov. | +0.00 | — | 77 | ❌ L | -1.00 |
| 2026-11-13 | NY @ IND | ML | NY ML | 74.1% | 73.2% | ▼ en contra | -0.86 | — | 95 | ❌ L | -1.00 |
| 2026-11-13 | NY @ IND | Spread | NY -8.5 | -8.5 | -7.5 | ▼ en contra | -1.00 | STEAM | 77 | ❌ L | -1.00 |
| 2026-11-13 | NY @ IND | Total | Over 219.5 | 219.5 | 219.5 | = sin mov. | +0.00 | — | 86 | ❌ L | -1.00 |
| 2026-11-12 | CHA @ PHX | ML | CHA ML | 33.1% | 34.3% | ▲ a favor | +1.16 | RLM | 10 | ❌ L | -1.00 |
| 2026-11-12 | CHA @ PHX | Spread | PHX -6.5 | -6.5 | -6.5 | = sin mov. | +0.00 | — | 76 | ❌ L | -1.00 |
| 2026-11-12 | CHA @ PHX | Total | Over 214.5 | 214.5 | 214.5 | = sin mov. | +0.00 | — | 85 | ❌ L | -1.00 |
| 2026-11-12 | DAL @ MIN | ML | MIN ML | 66.3% | 66.3% | = sin mov. | +0.00 | — | 75 | ✅ W | +0.45 |
| 2026-11-12 | DAL @ MIN | Spread | MIN -5.5 | -5.5 | -5.5 | = sin mov. | +0.00 | — | 41 | ✅ W | +0.88 |
| 2026-11-12 | DAL @ MIN | Total | Over 225.5 | 225.5 | 226.5 | ▲ a favor | +1.00 | — | 75 | ✅ W | +0.89 |
| 2026-11-12 | DET @ WSH | ML | DET ML | 78.6% | 78.2% | = sin mov. | -0.34 | — | 92 | ✅ W | +0.22 |
| 2026-11-12 | DET @ WSH | Spread | DET -10.5 | -10.5 | -9.5 | ▼ en contra | -1.00 | STEAM | 62 | ❌ L | -1.00 |
| 2026-11-12 | DET @ WSH | Total | Over 220.5 | 220.5 | 223.5 | ▲ a favor | +3.00 | GRADUAL | 78 | ✅ W | +0.89 |
| 2026-11-12 | TOR @ PHI | ML | TOR ML | 29.9% | 29.5% | = sin mov. | -0.49 | RLM | 6 | ❌ L | -1.00 |
| 2026-11-12 | TOR @ PHI | Spread | TOR +7.5 | +7.5 | +7.5 | = sin mov. | -0.00 | RLM,STEAM | 34 | ❌ L | -1.00 |
| 2026-11-12 | TOR @ PHI | Total | Over 223.5 | 223.5 | 222.5 | ▼ en contra | -1.00 | — | 77 | ✅ W | +0.87 |
| 2026-11-11 | OKC @ POR | ML | POR ML | 49.1% | 57.1% | ▲ a favor | +8.02 | INFO,RLM | 45 | ✅ W | +0.95 |
| 2026-11-11 | OKC @ POR | Spread | POR +1.5 | +1.5 | -2.5 | ▲ a favor | +4.00 | INFO,RLM | 44 | ✅ W | +0.85 |
| 2026-11-11 | OKC @ POR | Total | Under 225.5 | 225.5 | 224.5 | ▲ a favor | +1.00 | — | 20 | ❌ L | -1.00 |
| 2026-11-11 | GS @ HOU | ML | GS ML | 30.3% | 31.5% | ▲ a favor | +1.17 | — | 40 | ❌ L | -1.00 |
| 2026-11-11 | GS @ HOU | Spread | HOU -6.5 | -6.5 | -6.5 | = sin mov. | +0.00 | — | 36 | ✅ W | +0.87 |
| 2026-11-11 | GS @ HOU | Total | Over 219.5 | 219.5 | 219.5 | = sin mov. | +0.00 | — | 85 | ✅ W | +0.87 |
| 2026-11-11 | ORL @ UTAH | ML | UTAH ML | 38.4% | 38.4% | = sin mov. | +0.00 | — | 9 | ❌ L | -1.00 |
| 2026-11-11 | ORL @ UTAH | Spread | UTAH +4.5 | +4.5 | +4.5 | = sin mov. | +0.00 | INFO,STEAM | 28 | ❌ L | -1.00 |
| 2026-11-11 | ORL @ UTAH | Total | Over 214.5 | 214.5 | 216.5 | ▲ a favor | +2.00 | RLM,STEAM | 78 | ✅ W | +0.91 |
| 2026-11-11 | BKN @ NO | ML | BKN ML | 40.7% | 43.7% | ▲ a favor | +2.99 | RLM | 13 | ✅ W | +1.36 |
| 2026-11-11 | BKN @ NO | Spread | BKN +3.5 | +3.5 | +2.5 | ▲ a favor | +1.00 | RLM,STEAM | 35 | ✅ W | +0.88 |
| 2026-11-11 | BKN @ NO | Total | Under 228.5 | 228.5 | 228.5 | = sin mov. | -0.00 | — | 42 | ❌ L | -1.00 |
| 2026-11-11 | DEN @ MEM | ML | MEM ML | 40.1% | 40.7% | ▲ a favor | +0.58 | — | 16 | ❌ L | -1.00 |
| 2026-11-11 | DEN @ MEM | Spread | MEM +3.5 | +3.5 | +3.5 | = sin mov. | +0.00 | STEAM | 38 | ❌ L | -1.00 |
| 2026-11-11 | DEN @ MEM | Total | Over 229.5 | 229.5 | 230.5 | ▲ a favor | +1.00 | — | 73 | ✅ W | +0.93 |
| 2026-11-11 | LAL @ MIL | ML | LAL ML | 85.3% | 86.7% | ▲ a favor | +1.36 | — | 98 | ✅ W | +0.13 |
| 2026-11-11 | LAL @ MIL | Spread | LAL -14.5 | -14.5 | -14.5 | = sin mov. | -0.00 | STEAM | 88 | ❌ L | -1.00 |
| 2026-11-11 | LAL @ MIL | Total | Over 228.5 | 228.5 | 230.5 | ▲ a favor | +2.00 | RLM,STEAM | 68 | ✅ W | +0.89 |
| 2026-11-11 | SA @ CHI | ML | SA ML | 88.7% | 88.6% | = sin mov. | -0.13 | — | 97 | ✅ W | +0.08 |
| 2026-11-11 | SA @ CHI | Spread | SA -15.5 | -15.5 | -15.5 | = sin mov. | -0.00 | — | 85 | ❌ L | -1.00 |
| 2026-11-11 | SA @ CHI | Total | Under 237.5 | 237.5 | 237.5 | = sin mov. | -0.00 | GRADUAL,INFO | 42 | ❌ L | -1.00 |
| 2026-11-11 | BOS @ TOR | ML | TOR ML | 33.8% | 36.3% | ▲ a favor | +2.46 | GRADUAL,RLM | 4 | ❌ L | -1.00 |
| 2026-11-11 | BOS @ TOR | Spread | TOR +5.5 | +5.5 | +4.5 | ▲ a favor | +1.00 | RLM,STEAM | 14 | ✅ W | +0.93 |
| 2026-11-11 | BOS @ TOR | Total | Over 215.5 | 215.5 | 215.5 | = sin mov. | +0.00 | — | 82 | ❌ L | -1.00 |
| 2026-11-11 | CLE @ NY | ML | NY ML | 61.6% | 65.7% | ▲ a favor | +4.12 | GRADUAL | 91 | ❌ L | -1.00 |
| 2026-11-11 | CLE @ NY | Spread | NY -3.5 | -3.5 | -4.5 | ▲ a favor | +1.00 | STEAM | 77 | ❌ L | -1.00 |
| 2026-11-11 | CLE @ NY | Total | Over 221.5 | 221.5 | 220.5 | ▼ en contra | -1.00 | — | 73 | ✅ W | +0.89 |
| 2026-11-11 | WSH @ IND | ML | IND ML | 57.2% | 58.2% | ▲ a favor | +1.03 | — | 64 | ✅ W | +0.68 |
| 2026-11-11 | WSH @ IND | Spread | IND -2.5 | -2.5 | -3.5 | ▲ a favor | +1.00 | STEAM | 45 | ✅ W | +0.87 |
| 2026-11-11 | WSH @ IND | Total | Under 228.5 | 228.5 | 227.5 | ▲ a favor | +1.00 | — | 31 | ✅ W | +0.88 |
| 2026-11-10 | OKC @ POR | ML | OKC ML | 53.4% | 51.8% | ▼ en contra | -1.61 | — | 88 | ❌ L | -1.00 |
| 2026-11-10 | OKC @ POR | Spread | OKC -1.5 | -1.5 | -1.5 | = sin mov. | -0.00 | — | 94 | ❌ L | -1.00 |
| 2026-11-10 | OKC @ POR | Total | Under 226.5 | 226.5 | 226.5 | = sin mov. | -0.00 | — | 18 | ✅ W | +0.88 |
| 2026-11-10 | ORL @ SAC | ML | SAC ML | 33.1% | 34.3% | ▲ a favor | +1.16 | RLM | 15 | ❌ L | -1.00 |
| 2026-11-10 | ORL @ SAC | Spread | SAC +5.5 | +5.5 | +5.5 | = sin mov. | +0.00 | — | 42 | ❌ L | -1.00 |
| 2026-11-10 | ORL @ SAC | Total | Over 222.5 | 222.5 | 222.5 | = sin mov. | +0.00 | — | 80 | ❌ L | -1.00 |
| 2026-11-10 | LAC @ PHX | ML | LAC ML | 39.2% | 38.4% | ▼ en contra | -0.77 | — | 13 | ❌ L | -1.00 |
| 2026-11-10 | LAC @ PHX | Spread | LAC +3.5 | +3.5 | +3.5 | = sin mov. | -0.00 | — | 27 | ❌ L | -1.00 |
| 2026-11-10 | LAC @ PHX | Total | Over 224.5 | 224.5 | 224.5 | = sin mov. | +0.00 | RLM | 78 | ✅ W | +0.93 |
| 2026-11-10 | MIA @ UTAH | ML | UTAH ML | 22.9% | 25.6% | ▲ a favor | +2.63 | INFO,RLM | 5 | ❌ L | -1.00 |
| 2026-11-10 | MIA @ UTAH | Spread | UTAH +9.5 | +9.5 | +8.5 | ▲ a favor | +1.00 | INFO,RLM | 21 | ✅ W | +0.87 |
| 2026-11-10 | MIA @ UTAH | Total | Over 227.5 | 227.5 | 227.5 | = sin mov. | +0.00 | RLM,STEAM | 73 | ❌ L | -1.00 |
| 2026-11-10 | BOS @ PHI | ML | BOS ML | 51.8% | 53.2% | ▲ a favor | +1.40 | RLM | 38 | ✅ W | +0.85 |
| 2026-11-10 | BOS @ PHI | Spread | PHI +1.5 | +1.5 | +1.5 | = sin mov. | +0.00 | — | 60 | ❌ L | -1.00 |
| 2026-11-10 | BOS @ PHI | Total | Over 217.5 | 217.5 | 216.5 | ▼ en contra | -1.00 | — | 85 | ✅ W | +0.93 |
| 2026-11-10 | MIL @ NY | ML | NY ML | 87.5% | 87.9% | = sin mov. | +0.31 | — | 96 | ✅ W | +0.10 |
| 2026-11-10 | MIL @ NY | Spread | NY -15.5 | -15.5 | -15.5 | = sin mov. | +0.00 | INFO | 79 | ✅ W | +0.91 |
| 2026-11-10 | MIL @ NY | Total | Over 221.5 | 221.5 | 221.5 | = sin mov. | +0.00 | — | 79 | ❌ L | -1.00 |
| 2026-11-09 | NO @ GS | ML | NO ML | 21.4% | 18.9% | ▼ en contra | -2.57 | — | 4 | ❌ L | -1.00 |
| 2026-11-09 | NO @ GS | Spread | NO +9.5 | +9.5 | +10.5 | ▼ en contra | -1.00 | STEAM | 23 | ❌ L | -1.00 |
| 2026-11-09 | NO @ GS | Total | Under 231.5 | 231.5 | 228.5 | ▲ a favor | +3.00 | RLM | 24 | ✅ W | +0.88 |
| 2026-11-09 | SA @ PHX | ML | SA ML | 75.7% | 76.7% | ▲ a favor | +0.95 | — | 95 | ✅ W | +0.27 |
| 2026-11-09 | SA @ PHX | Spread | SA -8.5 | -8.5 | -8.5 | = sin mov. | -0.00 | STEAM | 77 | ✅ W | +0.91 |
| 2026-11-09 | SA @ PHX | Total | Under 226.5 | 226.5 | 225.5 | ▲ a favor | +1.00 | — | 21 | ✅ W | +0.88 |
| 2026-11-09 | DEN @ HOU | ML | DEN ML | 39.1% | 36.9% | ▼ en contra | -2.13 | — | 23 | ❌ L | -1.00 |
| 2026-11-09 | DEN @ HOU | Spread | DEN +4.5 | +4.5 | +4.5 | = sin mov. | -0.00 | — | 56 | ❌ L | -1.00 |
| 2026-11-09 | DEN @ HOU | Total | Over 223.5 | 223.5 | 224.5 | ▲ a favor | +1.00 | — | 82 | ❌ L | -1.00 |
| 2026-11-09 | IND @ DAL | ML | DAL ML | 60.5% | 63.1% | ▲ a favor | +2.58 | GRADUAL | 91 | ✅ W | +0.59 |
| 2026-11-09 | IND @ DAL | Spread | DAL -3.5 | -3.5 | -4.5 | ▲ a favor | +1.00 | — | 79 | ❌ L | -1.00 |
| 2026-11-09 | IND @ DAL | Total | Over 226.5 | 226.5 | 227.5 | ▲ a favor | +1.00 | — | 78 | ✅ W | +0.95 |
| 2026-11-09 | MEM @ TOR | ML | TOR ML | 56.3% | 47.8% | ▼ en contra | -8.55 | INFO,RLM | 72 | ❌ L | -1.00 |
| 2026-11-09 | MEM @ TOR | Spread | TOR -2.5 | -2.5 | +1.5 | ▼ en contra | -4.00 | INFO,RLM | 58 | ❌ L | -1.00 |
| 2026-11-09 | MEM @ TOR | Total | Over 228.5 | 228.5 | 225.5 | ▼ en contra | -3.00 | INFO,RLM | 71 | ❌ L | -1.00 |
| 2026-11-09 | CLE @ CHA | ML | CHA ML | 26.0% | 26.6% | ▲ a favor | +0.65 | — | 3 | ✅ W | +2.70 |
| 2026-11-09 | CLE @ CHA | Spread | CHA +8.5 | +8.5 | +8.5 | = sin mov. | +0.00 | STEAM | 15 | ✅ W | +0.96 |
| 2026-11-09 | CLE @ CHA | Total | Over 215.5 | 215.5 | 215.5 | = sin mov. | +0.00 | — | 81 | ✅ W | +0.93 |
| 2026-11-09 | LAL @ ATL | ML | ATL ML | 52.3% | 56.6% | ▲ a favor | +4.30 | INFO,RLM | 24 | ❌ L | -1.00 |
| 2026-11-09 | LAL @ ATL | Spread | ATL -1.5 | -1.5 | -2.5 | ▲ a favor | +1.00 | INFO,RLM | 23 | ❌ L | -1.00 |
| 2026-11-09 | LAL @ ATL | Total | Under 236.5 | 236.5 | 233.5 | ▲ a favor | +3.00 | INFO,RLM | 20 | ❌ L | -1.00 |
| 2026-11-09 | WSH @ DET | ML | DET ML | 80.5% | 77.3% | ▼ en contra | -3.26 | INFO | 95 | ✅ W | +0.19 |
| 2026-11-09 | WSH @ DET | Spread | DET -10.5 | -10.5 | -9.5 | ▼ en contra | -1.00 | INFO | 73 | ✅ W | +0.96 |
| 2026-11-09 | WSH @ DET | Total | Over 219.5 | 219.5 | 218.5 | ▼ en contra | -1.00 | — | 78 | ✅ W | +0.93 |
| 2026-11-08 | MIA @ SAC | ML | SAC ML | 21.5% | 18.2% | ▼ en contra | -3.37 | — | 6 | ❌ L | -1.00 |
| 2026-11-08 | MIA @ SAC | Spread | SAC +10.5 | +10.5 | +11.5 | ▼ en contra | -1.00 | INFO,STEAM | 38 | ✅ W | +0.89 |
| 2026-11-08 | MIA @ SAC | Total | Under 237.5 | 237.5 | 235.5 | ▲ a favor | +2.00 | — | 43 | ✅ W | +0.88 |
| 2026-11-08 | NO @ LAC | ML | LAC ML | 47.4% | 45.9% | ▼ en contra | -1.43 | — | 33 | ✅ W | +1.03 |
| 2026-11-08 | NO @ LAC | Spread | LAC +1.5 | +1.5 | +1.5 | = sin mov. | +0.00 | — | 30 | ✅ W | +0.91 |
| 2026-11-08 | NO @ LAC | Total | Under 226.5 | 226.5 | 225.5 | ▲ a favor | +1.00 | RLM | 26 | ❌ L | -1.00 |
| 2026-11-08 | BOS @ MIL | ML | MIL ML | 15.3% | 14.7% | ▼ en contra | -0.60 | — | 3 | ❌ L | -1.00 |
| 2026-11-08 | BOS @ MIL | Spread | BOS -12.5 | -12.5 | -13.5 | ▲ a favor | +1.00 | STEAM | 77 | ✅ W | +0.86 |
| 2026-11-08 | BOS @ MIL | Total | Over 221.5 | 221.5 | 222.5 | ▲ a favor | +1.00 | — | 75 | ❌ L | -1.00 |
| 2026-11-08 | BKN @ DAL | ML | BKN ML | 27.6% | 27.6% | = sin mov. | -0.00 | — | 6 | ❌ L | -1.00 |
| 2026-11-08 | BKN @ DAL | Spread | BKN +7.5 | +7.5 | +7.5 | = sin mov. | -0.00 | — | 27 | ❌ L | -1.00 |
| 2026-11-08 | BKN @ DAL | Total | Under 222.5 | 222.5 | 223.5 | ▼ en contra | -1.00 | — | 25 | ❌ L | -1.00 |
| 2026-11-08 | UTAH @ MIN | ML | MIN ML | 83.2% | 84.1% | ▲ a favor | +0.92 | — | 96 | ✅ W | +0.15 |
| 2026-11-08 | UTAH @ MIN | Spread | MIN -12.5 | -12.5 | -12.5 | = sin mov. | +0.00 | STEAM | 78 | ✅ W | +0.97 |
| 2026-11-08 | UTAH @ MIN | Total | Under 221.5 | 221.5 | 222.5 | ▼ en contra | -1.00 | — | 23 | ✅ W | +0.93 |
| 2026-11-08 | LAL @ DET | ML | DET ML | 69.7% | 70.5% | ▲ a favor | +0.86 | — | 60 | ❌ L | -1.00 |
| 2026-11-08 | LAL @ DET | Spread | DET -7.5 | -7.5 | -8.5 | ▲ a favor | +1.00 | STEAM | 56 | ❌ L | -1.00 |
| 2026-11-08 | LAL @ DET | Total | Over 217.5 | 217.5 | 216.5 | ▼ en contra | -1.00 | — | 83 | ✅ W | +0.93 |
| 2026-11-07 | SA @ POR | ML | SA ML | 64.6% | 65.7% | ▲ a favor | +1.16 | — | 90 | ✅ W | +0.49 |
| 2026-11-07 | SA @ POR | Spread | SA -5.5 | -5.5 | -5.5 | = sin mov. | -0.00 | STEAM | 69 | ✅ W | +0.93 |
| 2026-11-07 | SA @ POR | Total | Over 225.5 | 225.5 | 228.5 | ▲ a favor | +3.00 | INFO | 81 | ✅ W | +0.87 |
| 2026-11-07 | HOU @ PHX | ML | PHX ML | 29.9% | 30.3% | = sin mov. | +0.37 | — | 6 | ✅ W | +2.21 |
| 2026-11-07 | HOU @ PHX | Spread | PHX +6.5 | +6.5 | +6.5 | = sin mov. | +0.00 | — | 18 | ✅ W | +0.91 |
| 2026-11-07 | HOU @ PHX | Total | Over 223.5 | 223.5 | 223.5 | = sin mov. | +0.00 | — | 83 | ❌ L | -1.00 |
| 2026-11-07 | ORL @ GS | ML | ORL ML | 34.3% | 27.4% | ▼ en contra | -6.84 | STEAM | 4 | ❌ L | -1.00 |
| 2026-11-07 | ORL @ GS | Spread | ORL +5.5 | +5.5 | +7.5 | ▼ en contra | -2.00 | INFO,STEAM | 12 | ❌ L | -1.00 |
| 2026-11-07 | ORL @ GS | Total | Over 222.5 | 222.5 | 220.5 | ▼ en contra | -2.00 | STEAM | 83 | ✅ W | +0.91 |
| 2026-11-07 | NY @ CLE | ML | CLE ML | 35.6% | 36.3% | ▲ a favor | +0.79 | — | 26 | ❌ L | -1.00 |
| 2026-11-07 | NY @ CLE | Spread | NY -4.5 | -4.5 | -4.5 | = sin mov. | -0.00 | INFO,STEAM | 54 | ✅ W | +0.92 |
| 2026-11-07 | NY @ CLE | Total | Over 222.5 | 222.5 | 222.5 | = sin mov. | +0.00 | INFO,RLM | 78 | ❌ L | -1.00 |
| 2026-11-07 | WSH @ OKC | ML | OKC ML | 82.3% | 82.8% | = sin mov. | +0.47 | — | 96 | ✅ W | +0.17 |
| 2026-11-07 | WSH @ OKC | Spread | OKC -12.5 | -12.5 | -12.5 | = sin mov. | +0.00 | INFO,STEAM | 78 | ✅ W | +0.97 |
| 2026-11-07 | WSH @ OKC | Total | Over 222.5 | 222.5 | 223.5 | ▲ a favor | +1.00 | — | 83 | ❌ L | -1.00 |
| 2026-11-07 | BKN @ ATL | ML | ATL ML | 70.1% | 69.7% | = sin mov. | -0.35 | INFO | 94 | ✅ W | +0.37 |
| 2026-11-07 | BKN @ ATL | Spread | ATL -7.5 | -7.5 | -6.5 | ▼ en contra | -1.00 | STEAM | 76 | ❌ L | -1.00 |
| 2026-11-07 | BKN @ ATL | Total | Under 227.5 | 227.5 | 226.5 | ▲ a favor | +1.00 | STEAM | 27 | ❌ L | -1.00 |
| 2026-11-07 | DEN @ IND | ML | DEN ML | 72.4% | 73.4% | ▲ a favor | +1.01 | — | 94 | ✅ W | +0.33 |
| 2026-11-07 | DEN @ IND | Spread | DEN -7.5 | -7.5 | -8.5 | ▲ a favor | +1.00 | STEAM | 81 | ✅ W | +0.94 |
| 2026-11-07 | DEN @ IND | Total | Over 229.5 | 229.5 | 229.5 | = sin mov. | +0.00 | — | 75 | ❌ L | -1.00 |
| 2026-11-06 | POR @ LAL | ML | POR ML | 41.8% | 41.8% | = sin mov. | -0.00 | — | 17 | ❌ L | -1.00 |
| 2026-11-06 | POR @ LAL | Spread | POR +3.5 | +3.5 | +3.5 | = sin mov. | -0.00 | — | 30 | ❌ L | -1.00 |
| 2026-11-06 | POR @ LAL | Total | Under 231.5 | 231.5 | 231.5 | = sin mov. | -0.00 | — | 15 | ❌ L | -1.00 |
| 2026-11-06 | SA @ SAC | ML | SAC ML | 10.6% | 10.6% | = sin mov. | +0.00 | — | 4 | ❌ L | -1.00 |
| 2026-11-06 | SA @ SAC | Spread | SA -17.5 | -17.5 | -17.5 | = sin mov. | -0.00 | — | 73 | ❌ L | -1.00 |
| 2026-11-06 | SA @ SAC | Total | Under 231.5 | 231.5 | 231.5 | = sin mov. | -0.00 | — | 32 | ❌ L | -1.00 |
| 2026-11-06 | MIN @ NO | ML | NO ML | 40.0% | 40.0% | = sin mov. | +0.00 | — | 14 | ❌ L | -1.00 |
| 2026-11-06 | MIN @ NO | Spread | NO +3.5 | +3.5 | +3.5 | = sin mov. | +0.00 | — | 32 | ❌ L | -1.00 |
| 2026-11-06 | MIN @ NO | Total | Under 230.5 | 230.5 | 230.5 | = sin mov. | -0.00 | — | 28 | ✅ W | +0.93 |
| 2026-11-06 | OKC @ MEM | ML | OKC ML | 60.8% | 61.0% | = sin mov. | +0.15 | — | 86 | ✅ W | +0.58 |
| 2026-11-06 | OKC @ MEM | Spread | OKC -4.5 | -4.5 | -3.5 | ▼ en contra | -1.00 | STEAM | 74 | ✅ W | +0.96 |
| 2026-11-06 | OKC @ MEM | Total | Over 223.5 | 223.5 | 224.5 | ▲ a favor | +1.00 | — | 79 | ✅ W | +0.93 |
| 2026-11-06 | TOR @ MIL | ML | TOR ML | 62.2% | 59.3% | ▼ en contra | -2.86 | INFO,RLM | 88 | ✅ W | +0.54 |
| 2026-11-06 | TOR @ MIL | Spread | TOR -4.5 | -4.5 | -3.5 | ▼ en contra | -1.00 | INFO,RLM | 66 | ✅ W | +0.91 |
| 2026-11-06 | TOR @ MIL | Total | Under 228.5 | 228.5 | 228.5 | = sin mov. | -0.00 | — | 38 | ✅ W | +0.95 |
| 2026-11-06 | UTAH @ DAL | ML | UTAH ML | 30.3% | 30.9% | ▲ a favor | +0.56 | — | 5 | ❌ L | -1.00 |
| 2026-11-06 | UTAH @ DAL | Spread | DAL -6.5 | -6.5 | -6.5 | = sin mov. | +0.00 | — | 85 | ✅ W | +0.88 |
| 2026-11-06 | UTAH @ DAL | Total | Under 225.5 | 225.5 | 226.5 | ▼ en contra | -1.00 | — | 22 | ✅ W | +0.93 |
| 2026-11-06 | PHI @ CLE | ML | CLE ML | 42.7% | 42.1% | ▼ en contra | -0.58 | — | 13 | ✅ W | +1.25 |
| 2026-11-06 | PHI @ CLE | Spread | CLE +2.5 | +2.5 | +2.5 | = sin mov. | +0.00 | — | 16 | ✅ W | +0.91 |
| 2026-11-06 | PHI @ CLE | Total | Over 231.5 | 231.5 | 232.5 | ▲ a favor | +1.00 | RLM | 63 | ❌ L | -1.00 |
| 2026-11-06 | BOS @ CHA | ML | CHA ML | 23.3% | 22.3% | ▼ en contra | -1.03 | — | 4 | ❌ L | -1.00 |
| 2026-11-06 | BOS @ CHA | Spread | CHA +10.5 | +10.5 | +10.5 | = sin mov. | +0.00 | — | 19 | ❌ L | -1.00 |
| 2026-11-06 | BOS @ CHA | Total | Over 208.5 | 208.5 | 209.5 | ▲ a favor | +1.00 | STEAM | 85 | ❌ L | -1.00 |
| 2026-11-06 | WSH @ ATL | ML | ATL ML | 69.4% | 72.6% | ▲ a favor | +3.14 | — | 82 | ✅ W | +0.38 |
| 2026-11-06 | WSH @ ATL | Spread | ATL -6.5 | -6.5 | -8.5 | ▲ a favor | +2.00 | — | 49 | ✅ W | +0.86 |
| 2026-11-06 | WSH @ ATL | Total | Under 228.5 | 228.5 | 227.5 | ▲ a favor | +1.00 | — | 34 | ❌ L | -1.00 |
| 2026-11-05 | MIA @ GS | ML | MIA ML | 40.7% | 40.0% | ▼ en contra | -0.74 | — | 22 | ❌ L | -1.00 |
| 2026-11-05 | MIA @ GS | Spread | MIA +3.5 | +3.5 | +3.5 | = sin mov. | -0.00 | — | 49 | ❌ L | -1.00 |
| 2026-11-05 | MIA @ GS | Total | Over 235.5 | 235.5 | 236.5 | ▲ a favor | +1.00 | — | 72 | ❌ L | -1.00 |
| 2026-11-05 | ORL @ PHX | ML | PHX ML | 51.8% | 52.5% | ▲ a favor | +0.76 | RLM | 68 | ✅ W | +0.85 |
| 2026-11-05 | ORL @ PHX | Spread | PHX -1.5 | -1.5 | -1.5 | = sin mov. | +0.00 | — | 65 | ✅ W | +0.98 |
| 2026-11-05 | ORL @ PHX | Total | Over 222.5 | 222.5 | 222.5 | = sin mov. | +0.00 | — | 77 | ❌ L | -1.00 |
| 2026-11-04 | MIA @ LAC | ML | LAC ML | 36.3% | 34.3% | ▼ en contra | -2.03 | — | 8 | ❌ L | -1.00 |
| 2026-11-04 | MIA @ LAC | Spread | LAC +4.5 | +4.5 | +5.5 | ▼ en contra | -1.00 | STEAM | 38 | ✅ W | +0.95 |
| 2026-11-04 | MIA @ LAC | Total | Over 233.5 | 233.5 | 233.5 | = sin mov. | +0.00 | — | 79 | ❌ L | -1.00 |
| 2026-11-04 | LAL @ SAC | ML | SAC ML | 17.6% | 16.8% | ▼ en contra | -0.77 | — | 3 | ❌ L | -1.00 |
| 2026-11-04 | LAL @ SAC | Spread | LAL -12.5 | -12.5 | -12.5 | = sin mov. | -0.00 | STEAM | 66 | ✅ W | +0.95 |
| 2026-11-04 | LAL @ SAC | Total | Under 234.5 | 234.5 | 233.5 | ▲ a favor | +1.00 | RLM | 18 | ✅ W | +0.91 |
| 2026-11-04 | DAL @ SA | ML | SA ML | 82.3% | 82.8% | = sin mov. | +0.47 | — | 93 | ✅ W | +0.17 |
| 2026-11-04 | DAL @ SA | Spread | SA -12.5 | -12.5 | -12.5 | = sin mov. | +0.00 | — | 42 | ❌ L | -1.00 |
| 2026-11-04 | DAL @ SA | Total | Under 226.5 | 226.5 | 226.5 | = sin mov. | -0.00 | RLM | 14 | ✅ W | +0.87 |
| 2026-11-04 | POR @ PHX | ML | POR ML | 58.3% | 57.2% | ▼ en contra | -1.09 | — | 85 | ✅ W | +0.65 |
| 2026-11-04 | POR @ PHX | Spread | POR -3.5 | -3.5 | -2.5 | ▼ en contra | -1.00 | STEAM | 57 | ✅ W | +0.97 |
| 2026-11-04 | POR @ PHX | Total | Under 227.5 | 227.5 | 227.5 | = sin mov. | -0.00 | — | 14 | ❌ L | -1.00 |
| 2026-11-04 | TOR @ DEN | ML | TOR ML | 36.9% | 35.7% | ▼ en contra | -1.22 | RLM | 11 | ❌ L | -1.00 |
| 2026-11-04 | TOR @ DEN | Spread | TOR +4.5 | +4.5 | +4.5 | = sin mov. | -0.00 | — | 45 | ❌ L | -1.00 |
| 2026-11-04 | TOR @ DEN | Total | Over 230.5 | 230.5 | 231.5 | ▲ a favor | +1.00 | — | 81 | ✅ W | +0.93 |
| 2026-11-04 | MIN @ HOU | ML | MIN ML | 28.7% | 29.4% | ▲ a favor | +0.69 | RLM | 10 | ✅ W | +2.35 |
| 2026-11-04 | MIN @ HOU | Spread | MIN +7.5 | +7.5 | +7.5 | = sin mov. | -0.00 | STEAM | 49 | ✅ W | +0.90 |
| 2026-11-04 | MIN @ HOU | Total | Over 220.5 | 220.5 | 219.5 | ▼ en contra | -1.00 | RLM | 87 | ✅ W | +0.92 |
| 2026-11-04 | CLE @ OKC | ML | OKC ML | 58.4% | 59.3% | ▲ a favor | +0.88 | — | 70 | ✅ W | +0.65 |
| 2026-11-04 | CLE @ OKC | Spread | OKC -3.5 | -3.5 | -3.5 | = sin mov. | +0.00 | RLM | 39 | ✅ W | +0.93 |
| 2026-11-04 | CLE @ OKC | Total | Over 226.5 | 226.5 | 226.5 | = sin mov. | +0.00 | — | 85 | ✅ W | +0.88 |
| 2026-11-04 | IND @ MEM | ML | MEM ML | 68.0% | 66.8% | ▼ en contra | -1.24 | GRADUAL,RLM | 91 | ❌ L | -1.00 |
| 2026-11-04 | IND @ MEM | Spread | MEM -6.5 | -6.5 | -5.5 | ▼ en contra | -1.00 | INFO,STEAM | 62 | ❌ L | -1.00 |
| 2026-11-04 | IND @ MEM | Total | Over 229.5 | 229.5 | 227.5 | ▼ en contra | -2.00 | RLM | 83 | ❌ L | -1.00 |
| 2026-11-04 | UTAH @ NO | ML | NO ML | 66.8% | 64.2% | ▼ en contra | -2.61 | — | 89 | ✅ W | +0.44 |
| 2026-11-04 | UTAH @ NO | Spread | NO -5.5 | -5.5 | -5.5 | = sin mov. | +0.00 | INFO,STEAM | 62 | ✅ W | +0.84 |
| 2026-11-04 | UTAH @ NO | Total | Under 232.5 | 232.5 | 231.5 | ▲ a favor | +1.00 | GRADUAL,RLM | 26 | ❌ L | -1.00 |
| 2026-11-04 | CHA @ BKN | ML | BKN ML | 39.7% | 39.5% | = sin mov. | -0.15 | — | 21 | ✅ W | +1.42 |
| 2026-11-04 | CHA @ BKN | Spread | BKN +3.5 | +3.5 | +3.5 | = sin mov. | +0.00 | STEAM | 49 | ✅ W | +0.91 |
| 2026-11-04 | CHA @ BKN | Total | Under 212.5 | 212.5 | 213.5 | ▼ en contra | -1.00 | — | 20 | ❌ L | -1.00 |
| 2026-11-04 | CHI @ NY | ML | NY ML | 82.3% | 81.8% | ▼ en contra | -0.54 | — | 96 | ✅ W | +0.17 |
| 2026-11-04 | CHI @ NY | Spread | NY -11.5 | -11.5 | -11.5 | = sin mov. | +0.00 | STEAM | 61 | ✅ W | +0.87 |
| 2026-11-04 | CHI @ NY | Total | Under 233.5 | 233.5 | 233.5 | = sin mov. | -0.00 | — | 30 | ❌ L | -1.00 |
| 2026-11-04 | MIL @ BOS | ML | MIL ML | 18.3% | 18.3% | = sin mov. | -0.00 | RLM | 4 | ❌ L | -1.00 |
| 2026-11-04 | MIL @ BOS | Spread | BOS -11.5 | -11.5 | -12.5 | ▲ a favor | +1.00 | INFO,RLM,STEAM | 62 | ❌ L | -1.00 |
| 2026-11-04 | MIL @ BOS | Total | Over 223.5 | 223.5 | 222.5 | ▼ en contra | -1.00 | GRADUAL,RLM | 80 | ❌ L | -1.00 |
| 2026-11-04 | ATL @ WSH | ML | ATL ML | 58.2% | 53.2% | ▼ en contra | -5.08 | INFO | 54 | ✅ W | +0.65 |
| 2026-11-04 | ATL @ WSH | Spread | ATL -2.5 | -2.5 | -1.5 | ▼ en contra | -1.00 | INFO,RLM,STEAM | 33 | ✅ W | +0.85 |
| 2026-11-04 | ATL @ WSH | Total | Under 232.5 | 232.5 | 229.5 | ▲ a favor | +3.00 | INFO,RLM | 38 | ✅ W | +0.92 |
| 2026-11-04 | PHI @ DET | ML | DET ML | 56.3% | 55.3% | ▼ en contra | -1.01 | RLM | 35 | ❌ L | -1.00 |
| 2026-11-04 | PHI @ DET | Spread | DET -2.5 | -2.5 | -2.5 | = sin mov. | +0.00 | — | 23 | ❌ L | -1.00 |
| 2026-11-04 | PHI @ DET | Total | Under 219.5 | 219.5 | 219.5 | = sin mov. | -0.00 | — | 22 | ✅ W | +0.89 |
| 2026-11-02 | MIA @ LAL | ML | LAL ML | 53.2% | 54.3% | ▲ a favor | +1.03 | GRADUAL | 70 | ✅ W | +0.80 |
| 2026-11-02 | MIA @ LAL | Spread | LAL -1.5 | -1.5 | -1.5 | = sin mov. | +0.00 | RLM,STEAM | 42 | ✅ W | +0.88 |
| 2026-11-02 | MIA @ LAL | Total | Under 236.5 | 236.5 | 238.5 | ▼ en contra | -2.00 | — | 12 | ❌ L | -1.00 |
| 2026-11-02 | PHX @ GS | ML | PHX ML | 42.6% | 44.7% | ▲ a favor | +2.04 | RLM | 13 | ❌ L | -1.00 |
| 2026-11-02 | PHX @ GS | Spread | PHX +2.5 | +2.5 | +2.5 | = sin mov. | -0.00 | — | 42 | ❌ L | -1.00 |
| 2026-11-02 | PHX @ GS | Total | Over 227.5 | 227.5 | 227.5 | = sin mov. | +0.00 | — | 92 | ✅ W | +0.87 |
| 2026-11-02 | TOR @ LAC | ML | TOR ML | 64.4% | 66.8% | ▲ a favor | +2.36 | INFO,RLM | 91 | ✅ W | +0.49 |
| 2026-11-02 | TOR @ LAC | Spread | TOR -4.5 | -4.5 | -6.5 | ▲ a favor | +2.00 | INFO,STEAM | 67 | ✅ W | +0.85 |
| 2026-11-02 | TOR @ LAC | Total | Under 221.5 | 221.5 | 219.5 | ▲ a favor | +2.00 | — | 8 | ❌ L | -1.00 |
| 2026-11-02 | POR @ DEN | ML | POR ML | 39.0% | 39.0% | = sin mov. | -0.00 | — | 21 | ✅ W | +1.46 |
| 2026-11-02 | POR @ DEN | Spread | POR +4.5 | +4.5 | +4.5 | = sin mov. | -0.00 | — | 53 | ✅ W | +0.89 |
| 2026-11-02 | POR @ DEN | Total | Under 230.5 | 230.5 | 231.5 | ▼ en contra | -1.00 | — | 9 | ✅ W | +0.95 |
| 2026-11-02 | BOS @ HOU | ML | BOS ML | 36.9% | 38.4% | ▲ a favor | +1.46 | — | 31 | ❌ L | -1.00 |
| 2026-11-02 | BOS @ HOU | Spread | BOS +4.5 | +4.5 | +4.5 | = sin mov. | -0.00 | STEAM | 60 | ❌ L | -1.00 |
| 2026-11-02 | BOS @ HOU | Total | Over 218.5 | 218.5 | 215.5 | ▼ en contra | -3.00 | GRADUAL,RLM | 94 | ❌ L | -1.00 |
| 2026-11-02 | UTAH @ SA | ML | SA ML | 88.6% | 88.6% | = sin mov. | +0.00 | — | 98 | ✅ W | +0.08 |
| 2026-11-02 | UTAH @ SA | Spread | SA -16.5 | -16.5 | -16.5 | = sin mov. | +0.00 | STEAM | 54 | ✅ W | +0.97 |
| 2026-11-02 | UTAH @ SA | Total | Under 229.5 | 229.5 | 226.5 | ▲ a favor | +3.00 | RLM | 15 | ✅ W | +0.91 |
| 2026-11-02 | MIL @ MIN | ML | MIN ML | 79.2% | 80.0% | ▲ a favor | +0.78 | — | 95 | ✅ W | +0.21 |
| 2026-11-02 | MIL @ MIN | Spread | MIN -11.5 | -11.5 | -11.5 | = sin mov. | +0.00 | INFO,STEAM | 55 | ✅ W | +0.95 |
| 2026-11-02 | MIL @ MIN | Total | Under 234.5 | 234.5 | 233.5 | ▲ a favor | +1.00 | INFO,RLM,STEAM | 17 | ✅ W | +0.87 |
| 2026-11-02 | NO @ MEM | ML | NO ML | 36.4% | 34.5% | ▼ en contra | -1.84 | RLM | 10 | ✅ W | +1.64 |
| 2026-11-02 | NO @ MEM | Spread | NO +5.5 | +5.5 | +5.5 | = sin mov. | -0.00 | — | 38 | ✅ W | +0.91 |
| 2026-11-02 | NO @ MEM | Total | Under 233.5 | 233.5 | 231.5 | ▲ a favor | +2.00 | RLM | 12 | ❌ L | -1.00 |
| 2026-11-02 | SAC @ DAL | ML | SAC ML | 22.9% | 28.2% | ▲ a favor | +5.29 | GRADUAL,RLM | 3 | ✅ W | +3.20 |
| 2026-11-02 | SAC @ DAL | Spread | SAC +10.5 | +10.5 | +7.5 | ▲ a favor | +3.00 | RLM,STEAM | 27 | ✅ W | +0.90 |
| 2026-11-02 | SAC @ DAL | Total | Under 232.5 | 232.5 | 232.5 | = sin mov. | -0.00 | RLM | 13 | ✅ W | +0.91 |
| 2026-11-02 | ATL @ IND | ML | IND ML | 36.1% | 21.8% | ▼ en contra | -14.27 | INFO | 14 | ❌ L | -1.00 |
| 2026-11-02 | ATL @ IND | Spread | IND +5.5 | +5.5 | +10.5 | ▼ en contra | -5.00 | INFO,STEAM | 39 | ✅ W | +0.87 |
| 2026-11-02 | ATL @ IND | Total | Over 231.5 | 231.5 | 226.5 | ▼ en contra | -5.00 | GRADUAL,RLM,STEAM | 85 | ❌ L | -1.00 |
| 2026-11-02 | BKN @ NY | ML | BKN ML | 12.8% | 13.0% | = sin mov. | +0.16 | — | 4 | ❌ L | -1.00 |
| 2026-11-02 | BKN @ NY | Spread | NY -14.5 | -14.5 | -14.5 | = sin mov. | +0.00 | — | 52 | ❌ L | -1.00 |
| 2026-11-02 | BKN @ NY | Total | Under 219.5 | 219.5 | 218.5 | ▲ a favor | +1.00 | RLM | 38 | ✅ W | +0.87 |
| 2026-11-02 | CHI @ PHI | ML | CHI ML | 19.0% | 19.5% | = sin mov. | +0.46 | RLM | 3 | ❌ L | -1.00 |
| 2026-11-02 | CHI @ PHI | Spread | CHI +10.5 | +10.5 | +10.5 | = sin mov. | -0.00 | RLM,STEAM | 30 | ❌ L | -1.00 |
| 2026-11-02 | CHI @ PHI | Total | Under 238.5 | 238.5 | 240.5 | ▼ en contra | -2.00 | — | 27 | ✅ W | +0.93 |
| 2026-11-02 | DET @ CHA | ML | CHA ML | 35.2% | 33.7% | ▼ en contra | -1.47 | GRADUAL | 7 | ❌ L | -1.00 |
| 2026-11-02 | DET @ CHA | Spread | CHA +5.5 | +5.5 | +5.5 | = sin mov. | +0.00 | STEAM | 15 | ❌ L | -1.00 |
| 2026-11-02 | DET @ CHA | Total | Under 209.5 | 209.5 | 209.5 | = sin mov. | -0.00 | — | 49 | ❌ L | -1.00 |
| 2026-11-02 | WSH @ ORL | ML | ORL ML | 57.3% | 58.2% | ▲ a favor | +0.92 | GRADUAL | 51 | ❌ L | -1.00 |
| 2026-11-02 | WSH @ ORL | Spread | ORL -2.5 | -2.5 | -2.5 | = sin mov. | +0.00 | RLM,STEAM | 29 | ❌ L | -1.00 |
| 2026-11-02 | WSH @ ORL | Total | Under 225.5 | 225.5 | 224.5 | ▲ a favor | +1.00 | — | 14 | ✅ W | +0.91 |
| 2026-11-02 | OKC @ CLE | ML | OKC ML | 38.4% | 39.1% | ▲ a favor | +0.68 | — | 21 | ✅ W | +1.50 |
| 2026-11-02 | OKC @ CLE | Spread | OKC +4.5 | +4.5 | +4.5 | = sin mov. | -0.00 | STEAM | 18 | ✅ W | +0.85 |
| 2026-11-02 | OKC @ CLE | Total | Under 229.5 | 229.5 | 229.5 | = sin mov. | -0.00 | — | 13 | ✅ W | +0.87 |
| 2026-11-01 | TOR @ LAL | ML | TOR ML | 42.8% | 39.6% | ▼ en contra | -3.17 | GRADUAL,RLM | 11 | ❌ L | -1.00 |
| 2026-11-01 | TOR @ LAL | Spread | TOR +2.5 | +2.5 | +3.5 | ▼ en contra | -1.00 | RLM,STEAM | 24 | ❌ L | -1.00 |
| 2026-11-01 | TOR @ LAL | Total | Under 224.5 | 224.5 | 223.5 | ▲ a favor | +1.00 | RLM | 14 | ❌ L | -1.00 |
| 2026-11-01 | LAC @ GS | ML | GS ML | 54.3% | 54.3% | = sin mov. | +0.00 | — | 84 | ✅ W | +0.77 |
| 2026-11-01 | LAC @ GS | Spread | GS -2.5 | -2.5 | -2.5 | = sin mov. | +0.00 | STEAM | 70 | ✅ W | +0.98 |
| 2026-11-01 | LAC @ GS | Total | Over 220.5 | 220.5 | 220.5 | = sin mov. | +0.00 | — | 80 | ✅ W | +0.89 |
| 2026-11-01 | BKN @ IND | ML | IND ML | 60.4% | 58.3% | ▼ en contra | -2.08 | RLM | 86 | ❌ L | -1.00 |
| 2026-11-01 | BKN @ IND | Spread | IND -3.5 | -3.5 | -3.5 | = sin mov. | +0.00 | — | 73 | ❌ L | -1.00 |
| 2026-11-01 | BKN @ IND | Total | Under 230.5 | 230.5 | 230.5 | = sin mov. | -0.00 | — | 23 | ✅ W | +0.93 |
| 2026-10-31 | OKC @ HOU | ML | OKC ML | 42.8% | 43.7% | ▲ a favor | +0.86 | — | 29 | ❌ L | -1.00 |
| 2026-10-31 | OKC @ HOU | Spread | OKC +2.5 | +2.5 | +2.5 | = sin mov. | -0.00 | — | 40 | ❌ L | -1.00 |
| 2026-10-31 | OKC @ HOU | Total | Under 219.5 | 219.5 | 219.5 | = sin mov. | -0.00 | — | 13 | ✅ W | +0.87 |
| 2026-10-31 | CLE @ MIL | ML | MIL ML | 23.4% | 25.9% | ▲ a favor | +2.50 | — | 6 | ❌ L | -1.00 |
| 2026-10-31 | CLE @ MIL | Spread | CLE -9.5 | -9.5 | -8.5 | ▼ en contra | -1.00 | STEAM | 68 | ✅ W | +0.89 |
| 2026-10-31 | CLE @ MIL | Total | Under 235.5 | 235.5 | 234.5 | ▲ a favor | +1.00 | RLM | 23 | ❌ L | -1.00 |
| 2026-10-31 | MIN @ SA | ML | MIN ML | 18.3% | 18.3% | = sin mov. | -0.00 | — | 9 | ❌ L | -1.00 |
| 2026-10-31 | MIN @ SA | Spread | MIN +12.5 | +12.5 | +12.5 | = sin mov. | -0.00 | — | 48 | ✅ W | +0.87 |
| 2026-10-31 | MIN @ SA | Total | Under 225.5 | 225.5 | 230.5 | ▼ en contra | -5.00 | INFO | 12 | ❌ L | -1.00 |
| 2026-10-31 | SAC @ MEM | ML | SAC ML | 24.3% | 28.2% | ▲ a favor | +3.92 | RLM,STEAM | 6 | ❌ L | -1.00 |
| 2026-10-31 | SAC @ MEM | Spread | SAC +8.5 | +8.5 | +7.5 | ▲ a favor | +1.00 | INFO,RLM,STEAM | 26 | ❌ L | -1.00 |
| 2026-10-31 | SAC @ MEM | Total | Over 230.5 | 230.5 | 229.5 | ▼ en contra | -1.00 | RLM | 86 | ✅ W | +0.95 |
| 2026-10-31 | ATL @ NO | ML | ATL ML | 61.6% | 63.7% | ▲ a favor | +2.05 | — | 87 | ❌ L | -1.00 |
| 2026-10-31 | ATL @ NO | Spread | ATL -4.5 | -4.5 | -5.5 | ▲ a favor | +1.00 | STEAM | 77 | ❌ L | -1.00 |
| 2026-10-31 | ATL @ NO | Total | Under 240.5 | 240.5 | 239.5 | ▲ a favor | +1.00 | — | 39 | ✅ W | +0.89 |
| 2026-10-31 | PHI @ CHA | ML | CHA ML | 50.4% | 45.7% | ▼ en contra | -4.71 | RLM,STEAM | 13 | ❌ L | -1.00 |
| 2026-10-31 | PHI @ CHA | Spread | CHA -1.5 | -1.5 | +2.5 | ▼ en contra | -4.00 | INFO,STEAM | 6 | ❌ L | -1.00 |
| 2026-10-31 | PHI @ CHA | Total | Under 213.5 | 213.5 | 212.5 | ▲ a favor | +1.00 | RLM | 20 | ✅ W | +0.91 |
| 2026-10-31 | POR @ UTAH | ML | UTAH ML | 27.4% | 30.9% | ▲ a favor | +3.50 | STEAM | 11 | ❌ L | -1.00 |
| 2026-10-31 | POR @ UTAH | Spread | POR -7.5 | -7.5 | -6.5 | ▼ en contra | -1.00 | STEAM | 72 | ✅ W | +0.89 |
| 2026-10-31 | POR @ UTAH | Total | Under 231.5 | 231.5 | 232.5 | ▼ en contra | -1.00 | STEAM | 18 | ✅ W | +0.93 |
| 2026-10-30 | DEN @ PHX | ML | PHX ML | 38.4% | 38.4% | = sin mov. | +0.00 | — | 10 | ❌ L | -1.00 |
| 2026-10-30 | DEN @ PHX | Spread | PHX +3.5 | +3.5 | +4.5 | ▼ en contra | -1.00 | STEAM | 25 | ❌ L | -1.00 |
| 2026-10-30 | DEN @ PHX | Total | Under 231.5 | 231.5 | 231.5 | = sin mov. | -0.00 | — | 12 | ❌ L | -1.00 |
| 2026-10-30 | LAL @ GS | ML | LAL ML | 57.2% | 56.3% | ▼ en contra | -0.86 | — | 69 | ❌ L | -1.00 |
| 2026-10-30 | LAL @ GS | Spread | LAL -3.5 | -3.5 | -2.5 | ▼ en contra | -1.00 | STEAM | 56 | ❌ L | -1.00 |
| 2026-10-30 | LAL @ GS | Total | Under 233.5 | 233.5 | 234.5 | ▼ en contra | -1.00 | — | 18 | ✅ W | +0.93 |
| 2026-10-30 | HOU @ DAL | ML | HOU ML | 67.5% | 63.7% | ▼ en contra | -3.81 | INFO | 86 | ❌ L | -1.00 |
| 2026-10-30 | HOU @ DAL | Spread | HOU -6.5 | -6.5 | -5.5 | ▼ en contra | -1.00 | INFO | 58 | ❌ L | -1.00 |
| 2026-10-30 | HOU @ DAL | Total | Over 223.5 | 223.5 | 223.5 | = sin mov. | +0.00 | — | 94 | ✅ W | +0.95 |
| 2026-10-30 | IND @ MIA | ML | MIA ML | 73.4% | 73.4% | = sin mov. | +0.00 | — | 89 | ✅ W | +0.31 |
| 2026-10-30 | IND @ MIA | Spread | MIA -8.5 | -8.5 | -8.5 | = sin mov. | +0.00 | — | 46 | ✅ W | +0.87 |
| 2026-10-30 | IND @ MIA | Total | Over 237.5 | 237.5 | 237.5 | = sin mov. | +0.00 | — | 86 | ✅ W | +0.91 |
| 2026-10-30 | LAC @ MIN | ML | LAC ML | 30.4% | 30.4% | = sin mov. | -0.00 | — | 7 | ❌ L | -1.00 |
| 2026-10-30 | LAC @ MIN | Spread | LAC +6.5 | +6.5 | +6.5 | = sin mov. | -0.00 | STEAM | 46 | ❌ L | -1.00 |
| 2026-10-30 | LAC @ MIN | Total | Under 223.5 | 223.5 | 222.5 | ▲ a favor | +1.00 | — | 12 | ❌ L | -1.00 |
| 2026-10-30 | CHI @ BOS | ML | CHI ML | 13.2% | 14.2% | ▲ a favor | +0.98 | — | 5 | ❌ L | -1.00 |
| 2026-10-30 | CHI @ BOS | Spread | BOS -15.5 | -15.5 | -14.5 | ▼ en contra | -1.00 | STEAM | 55 | ❌ L | -1.00 |
| 2026-10-30 | CHI @ BOS | Total | Under 235.5 | 235.5 | 236.5 | ▼ en contra | -1.00 | — | 17 | ❌ L | -1.00 |
| 2026-10-30 | DET @ BKN | ML | BKN ML | 27.4% | 27.4% | = sin mov. | +0.00 | — | 6 | ❌ L | -1.00 |
| 2026-10-30 | DET @ BKN | Spread | BKN +8.5 | +8.5 | +8.5 | = sin mov. | +0.00 | STEAM | 30 | ❌ L | -1.00 |
| 2026-10-30 | DET @ BKN | Total | Under 222.5 | 222.5 | 222.5 | = sin mov. | -0.00 | — | 14 | ✅ W | +0.89 |
| 2026-10-30 | NY @ PHI | ML | NY ML | 53.2% | 58.3% | ▲ a favor | +5.05 | STEAM | 49 | ❌ L | -1.00 |
| 2026-10-30 | NY @ PHI | Spread | NY -1.5 | -1.5 | -3.5 | ▲ a favor | +2.00 | INFO,RLM,STEAM | 33 | ❌ L | -1.00 |
| 2026-10-30 | NY @ PHI | Total | Under 226.5 | 226.5 | 225.5 | ▲ a favor | +1.00 | INFO,RLM | 16 | ✅ W | +0.93 |
| 2026-10-30 | ORL @ TOR | ML | TOR ML | 65.7% | 65.7% | = sin mov. | +0.00 | — | 93 | ❌ L | -1.00 |
| 2026-10-30 | ORL @ TOR | Spread | TOR -5.5 | -5.5 | -5.5 | = sin mov. | +0.00 | — | 81 | ❌ L | -1.00 |
| 2026-10-30 | ORL @ TOR | Total | Under 227.5 | 227.5 | 227.5 | = sin mov. | -0.00 | — | 10 | ❌ L | -1.00 |
| 2026-10-30 | CHA @ WSH | ML | CHA ML | 51.1% | 51.1% | = sin mov. | -0.00 | GRADUAL | 38 | ❌ L | -1.00 |
| 2026-10-30 | CHA @ WSH | Spread | CHA -1.5 | -1.5 | -1.5 | = sin mov. | -0.00 | — | 43 | ❌ L | -1.00 |
| 2026-10-30 | CHA @ WSH | Total | Over 218.5 | 218.5 | 218.5 | = sin mov. | +0.00 | RLM | 86 | ❌ L | -1.00 |
| 2026-10-29 | MEM @ POR | ML | POR ML | 71.4% | 71.0% | = sin mov. | -0.40 | — | 89 | ❌ L | -1.00 |
| 2026-10-29 | MEM @ POR | Spread | POR -7.5 | -7.5 | -7.5 | = sin mov. | +0.00 | INFO,STEAM | 64 | ❌ L | -1.00 |
| 2026-10-29 | MEM @ POR | Total | Under 232.5 | 232.5 | 232.5 | = sin mov. | -0.00 | RLM,STEAM | 14 | ✅ W | +0.95 |
| 2026-10-29 | CLE @ ATL | ML | ATL ML | 51.1% | 51.7% | ▲ a favor | +0.65 | RLM | 44 | ✅ W | +0.87 |
| 2026-10-29 | CLE @ ATL | Spread | ATL -1.5 | -1.5 | -1.5 | = sin mov. | +0.00 | — | 45 | ✅ W | +0.95 |
| 2026-10-29 | CLE @ ATL | Total | Under 237.5 | 237.5 | 237.5 | = sin mov. | -0.00 | — | 17 | ✅ W | +0.95 |
| 2026-10-29 | SAC @ NO | ML | SAC ML | 32.5% | 32.5% | = sin mov. | -0.00 | — | 14 | ❌ L | -1.00 |
| 2026-10-29 | SAC @ NO | Spread | SAC +6.5 | +6.5 | +6.5 | = sin mov. | -0.00 | INFO,STEAM | 32 | ❌ L | -1.00 |
| 2026-10-29 | SAC @ NO | Total | Under 236.5 | 236.5 | 234.5 | ▲ a favor | +2.00 | RLM | 30 | ❌ L | -1.00 |
| 2026-10-28 | LAL @ LAC | ML | LAC ML | 37.8% | 50.4% | ▲ a favor | +12.68 | INFO,RLM | 21 | ❌ L | -1.00 |
| 2026-10-28 | LAL @ LAC | Spread | LAL -4.5 | -4.5 | +1.5 | ▼ en contra | -6.00 | INFO,RLM | 68 | ✅ W | +0.91 |
| 2026-10-28 | LAL @ LAC | Total | Under 229.5 | 229.5 | 224.5 | ▲ a favor | +5.00 | INFO,RLM | 12 | ✅ W | +0.91 |
| 2026-10-28 | OKC @ DAL | ML | OKC ML | 65.7% | 63.1% | ▼ en contra | -2.65 | RLM | 89 | ❌ L | -1.00 |
| 2026-10-28 | OKC @ DAL | Spread | OKC -5.5 | -5.5 | -5.5 | = sin mov. | -0.00 | — | 61 | ❌ L | -1.00 |
| 2026-10-28 | OKC @ DAL | Total | Under 227.5 | 227.5 | 228.5 | ▼ en contra | -1.00 | — | 19 | ✅ W | +0.95 |
| 2026-10-28 | SA @ UTAH | ML | UTAH ML | 16.8% | 15.3% | ▼ en contra | -1.49 | — | 4 | ❌ L | -1.00 |
| 2026-10-28 | SA @ UTAH | Spread | SA -13.5 | -13.5 | -13.5 | = sin mov. | -0.00 | INFO,STEAM | 57 | ❌ L | -1.00 |
| 2026-10-28 | SA @ UTAH | Total | Under 233.5 | 233.5 | 232.5 | ▲ a favor | +1.00 | RLM | 14 | ✅ W | +0.89 |
| 2026-10-28 | DEN @ NO | ML | NO ML | 37.8% | 38.4% | ▲ a favor | +0.60 | RLM | 10 | ❌ L | -1.00 |
| 2026-10-28 | DEN @ NO | Spread | NO +4.5 | +4.5 | +4.5 | = sin mov. | +0.00 | — | 35 | ❌ L | -1.00 |
| 2026-10-28 | DEN @ NO | Total | Under 241.5 | 241.5 | 240.5 | ▲ a favor | +1.00 | — | 19 | ✅ W | +0.87 |
| 2026-10-28 | GS @ MIN | ML | GS ML | 39.6% | 39.6% | = sin mov. | -0.00 | — | 24 | ✅ W | +1.42 |
| 2026-10-28 | GS @ MIN | Spread | MIN -3.5 | -3.5 | -4.5 | ▲ a favor | +1.00 | STEAM | 60 | ❌ L | -1.00 |
| 2026-10-28 | GS @ MIN | Total | Under 227.5 | 227.5 | 227.5 | = sin mov. | -0.00 | — | 9 | ❌ L | -1.00 |
| 2026-10-28 | HOU @ MIL | ML | HOU ML | 74.1% | 74.1% | = sin mov. | -0.00 | — | 94 | ✅ W | +0.29 |
| 2026-10-28 | HOU @ MIL | Spread | HOU -8.5 | -8.5 | -8.5 | = sin mov. | -0.00 | — | 71 | ✅ W | +0.95 |
| 2026-10-28 | HOU @ MIL | Total | Over 226.5 | 226.5 | 226.5 | = sin mov. | +0.00 | — | 91 | ✅ W | +0.95 |
| 2026-10-28 | NY @ CHI | ML | NY ML | 70.5% | 70.5% | = sin mov. | -0.00 | — | 92 | ✅ W | +0.36 |
| 2026-10-28 | NY @ CHI | Spread | NY -6.5 | -6.5 | -6.5 | = sin mov. | -0.00 | INFO | 74 | ❌ L | -1.00 |
| 2026-10-28 | NY @ CHI | Total | Under 232.5 | 232.5 | 232.5 | = sin mov. | -0.00 | — | 19 | ❌ L | -1.00 |
| 2026-10-28 | ORL @ TOR | ML | ORL ML | 36.9% | 36.9% | = sin mov. | -0.00 | — | 14 | ❌ L | -1.00 |
| 2026-10-28 | ORL @ TOR | Spread | TOR -4.5 | -4.5 | -5.5 | ▲ a favor | +1.00 | STEAM | 72 | ✅ W | +0.91 |
| 2026-10-28 | ORL @ TOR | Total | Under 223.5 | 223.5 | 224.5 | ▼ en contra | -1.00 | — | 16 | ❌ L | -1.00 |
| 2026-10-28 | CHA @ DET | ML | CHA ML | 28.6% | 28.6% | = sin mov. | -0.00 | — | 7 | ❌ L | -1.00 |
| 2026-10-28 | CHA @ DET | Spread | CHA +7.5 | +7.5 | +7.5 | = sin mov. | -0.00 | — | 42 | ❌ L | -1.00 |
| 2026-10-28 | CHA @ DET | Total | Over 212.5 | 212.5 | 212.5 | = sin mov. | +0.00 | — | 87 | ❌ L | -1.00 |
| 2026-10-28 | MIA @ ATL | ML | ATL ML | 55.1% | 56.3% | ▲ a favor | +1.21 | — | 62 | ❌ L | -1.00 |
| 2026-10-28 | MIA @ ATL | Spread | ATL -1.5 | -1.5 | -2.5 | ▲ a favor | +1.00 | STEAM | 46 | ❌ L | -1.00 |
| 2026-10-28 | MIA @ ATL | Total | Under 241.5 | 241.5 | 243.5 | ▼ en contra | -2.00 | — | 24 | ❌ L | -1.00 |
| 2026-10-28 | PHI @ IND | ML | IND ML | 29.5% | 29.5% | = sin mov. | +0.00 | — | 10 | ❌ L | -1.00 |
| 2026-10-28 | PHI @ IND | Spread | IND +7.5 | +7.5 | +7.5 | = sin mov. | +0.00 | — | 31 | ✅ W | +0.95 |
| 2026-10-28 | PHI @ IND | Total | Under 234.5 | 234.5 | 234.5 | = sin mov. | -0.00 | — | 23 | ✅ W | +0.93 |
| 2026-10-28 | WSH @ CLE | ML | CLE ML | 76.6% | 76.6% | = sin mov. | +0.00 | — | 93 | ✅ W | +0.25 |
| 2026-10-28 | WSH @ CLE | Spread | CLE -10.5 | -10.5 | -9.5 | ▼ en contra | -1.00 | STEAM | 64 | ❌ L | -1.00 |
| 2026-10-28 | WSH @ CLE | Total | Under 239.5 | 239.5 | 240.5 | ▼ en contra | -1.00 | — | 20 | ✅ W | +0.87 |
| 2026-10-27 | POR @ LAL | ML | LAL ML | 53.2% | 51.1% | ▼ en contra | -2.16 | RLM | 77 | ❌ L | -1.00 |
| 2026-10-27 | POR @ LAL | Spread | POR +1.5 | +1.5 | +1.5 | = sin mov. | -0.00 | — | 37 | ✅ W | +0.95 |
| 2026-10-27 | POR @ LAL | Total | Under 233.5 | 233.5 | 234.5 | ▼ en contra | -1.00 | RLM | 14 | ❌ L | -1.00 |
| 2026-10-27 | DET @ NY | ML | DET ML | 39.6% | 39.1% | ▼ en contra | -0.55 | — | 36 | ❌ L | -1.00 |
| 2026-10-27 | DET @ NY | Spread | DET +4.5 | +4.5 | +4.5 | = sin mov. | -0.00 | INFO,STEAM | 74 | ❌ L | -1.00 |
| 2026-10-27 | DET @ NY | Total | Under 219.5 | 219.5 | 220.5 | ▼ en contra | -1.00 | — | 21 | ✅ W | +0.89 |
| 2026-10-27 | SAC @ SA | ML | SAC ML | 8.8% | 8.8% | = sin mov. | -0.00 | — | 7 | ❌ L | -1.00 |
| 2026-10-27 | SAC @ SA | Spread | SAC +18.5 | +18.5 | +19.5 | ▼ en contra | -1.00 | STEAM | 47 | ❌ L | -1.00 |
| 2026-10-27 | SAC @ SA | Total | Under 232.5 | 232.5 | 232.5 | = sin mov. | -0.00 | — | 23 | ❌ L | -1.00 |
| 2026-10-27 | BKN @ BOS | ML | BOS ML | 82.7% | 84.7% | ▲ a favor | +1.94 | — | 95 | ✅ W | +0.16 |
| 2026-10-27 | BKN @ BOS | Spread | BOS -12.5 | -12.5 | -13.5 | ▲ a favor | +1.00 | STEAM | 75 | ❌ L | -1.00 |
| 2026-10-27 | BKN @ BOS | Total | Over 222.5 | 222.5 | 223.5 | ▲ a favor | +1.00 | — | 89 | ✅ W | +0.91 |
| 2026-10-26 | GS @ DEN | ML | GS ML | 30.0% | 30.0% | = sin mov. | -0.00 | — | 9 | ✅ W | +2.20 |
| 2026-10-26 | GS @ DEN | Spread | GS +7.5 | +7.5 | +7.5 | = sin mov. | -0.00 | — | 43 | ✅ W | +0.87 |
| 2026-10-26 | GS @ DEN | Total | Under 236.5 | 236.5 | 236.5 | = sin mov. | -0.00 | — | 19 | ❌ L | -1.00 |
| 2026-10-26 | MEM @ UTAH | ML | MEM ML | 50.0% | 50.4% | = sin mov. | +0.43 | — | 51 | ✅ W | +0.91 |
| 2026-10-26 | MEM @ UTAH | Spread | UTAH +1.5 | +1.5 | +1.5 | = sin mov. | +0.00 | INFO | 46 | ❌ L | -1.00 |
| 2026-10-26 | MEM @ UTAH | Total | Over 237.5 | 237.5 | 237.5 | = sin mov. | +0.00 | — | 85 | ❌ L | -1.00 |
| 2026-10-26 | ATL @ HOU | ML | ATL ML | 35.5% | 36.9% | ▲ a favor | +1.38 | RLM | 10 | ❌ L | -1.00 |
| 2026-10-26 | ATL @ HOU | Spread | ATL +4.5 | +4.5 | +4.5 | = sin mov. | -0.00 | — | 33 | ❌ L | -1.00 |
| 2026-10-26 | ATL @ HOU | Total | Under 229.5 | 229.5 | 228.5 | ▲ a favor | +1.00 | RLM | 16 | ❌ L | -1.00 |
| 2026-10-26 | IND @ MIL | ML | IND ML | 61.6% | 58.3% | ▼ en contra | -3.34 | GRADUAL,RLM | 82 | ❌ L | -1.00 |
| 2026-10-26 | IND @ MIL | Spread | IND -4.5 | -4.5 | -3.5 | ▼ en contra | -1.00 | INFO | 54 | ❌ L | -1.00 |
| 2026-10-26 | IND @ MIL | Total | Over 238.5 | 238.5 | 239.5 | ▲ a favor | +1.00 | — | 75 | ❌ L | -1.00 |
| 2026-10-26 | PHX @ OKC | ML | OKC ML | 77.2% | 73.4% | ▼ en contra | -3.80 | INFO,RLM | 95 | ✅ W | +0.24 |
| 2026-10-26 | PHX @ OKC | Spread | OKC -10.5 | -10.5 | -8.5 | ▼ en contra | -2.00 | INFO,RLM | 56 | ✅ W | +0.91 |
| 2026-10-26 | PHX @ OKC | Total | Under 220.5 | 220.5 | 221.5 | ▼ en contra | -1.00 | — | 16 | ❌ L | -1.00 |
| 2026-10-26 | CHI @ BOS | ML | CHI ML | 15.3% | 15.3% | = sin mov. | -0.00 | — | 6 | ❌ L | -1.00 |
| 2026-10-26 | CHI @ BOS | Spread | CHI +14.5 | +14.5 | +14.5 | = sin mov. | -0.00 | STEAM | 58 | ❌ L | -1.00 |
| 2026-10-26 | CHI @ BOS | Total | Under 231.5 | 231.5 | 233.5 | ▼ en contra | -2.00 | STEAM | 28 | ❌ L | -1.00 |
| 2026-10-26 | DAL @ MIA | ML | DAL ML | 28.2% | 29.0% | ▲ a favor | +0.84 | GRADUAL | 10 | ✅ W | +2.40 |
| 2026-10-26 | DAL @ MIA | Spread | DAL +8.5 | +8.5 | +7.5 | ▲ a favor | +1.00 | STEAM | 65 | ✅ W | +0.87 |
| 2026-10-26 | DAL @ MIA | Total | Under 240.5 | 240.5 | 240.5 | = sin mov. | -0.00 | — | 45 | ✅ W | +0.91 |
| 2026-10-26 | MIN @ CLE | ML | MIN ML | 38.4% | 41.7% | ▲ a favor | +3.34 | GRADUAL,STEAM | 47 | ❌ L | -1.00 |
| 2026-10-26 | MIN @ CLE | Spread | MIN +4.5 | +4.5 | +3.5 | ▲ a favor | +1.00 | INFO,RLM,STEAM | 75 | ✅ W | +0.87 |
| 2026-10-26 | MIN @ CLE | Total | Under 233.5 | 233.5 | 234.5 | ▼ en contra | -1.00 | GRADUAL,RLM | 18 | ❌ L | -1.00 |
| 2026-10-26 | WSH @ CHA | ML | CHA ML | 55.1% | 56.3% | ▲ a favor | +1.21 | — | 63 | ✅ W | +0.74 |
| 2026-10-26 | WSH @ CHA | Spread | CHA -2.5 | -2.5 | -2.5 | = sin mov. | +0.00 | STEAM | 35 | ✅ W | +0.95 |
| 2026-10-26 | WSH @ CHA | Total | Over 227.5 | 227.5 | 225.5 | ▼ en contra | -2.00 | RLM,STEAM | 81 | ❌ L | -1.00 |
| 2026-10-25 | MEM @ SAC | ML | SAC ML | 40.7% | 40.0% | ▼ en contra | -0.63 | — | 16 | ❌ L | -1.00 |
| 2026-10-25 | MEM @ SAC | Spread | SAC +3.5 | +3.5 | +3.5 | = sin mov. | +0.00 | STEAM | 43 | ❌ L | -1.00 |
| 2026-10-25 | MEM @ SAC | Total | Under 236.5 | 236.5 | 234.5 | ▲ a favor | +2.00 | RLM,STEAM | 18 | ✅ W | +0.87 |
| 2026-10-25 | DET @ PHI | ML | DET ML | 50.4% | 53.2% | ▲ a favor | +2.81 | RLM | 36 | ✅ W | +0.89 |
| 2026-10-25 | DET @ PHI | Spread | DET -1.5 | -1.5 | -1.5 | = sin mov. | -0.00 | INFO,STEAM | 49 | ✅ W | +0.98 |
| 2026-10-25 | DET @ PHI | Total | Under 228.5 | 228.5 | 228.5 | = sin mov. | -0.00 | — | 15 | ✅ W | +0.89 |
| 2026-10-25 | LAC @ OKC | ML | LAC ML | 13.2% | 10.7% | ▼ en contra | -2.57 | — | 4 | ❌ L | -1.00 |
| 2026-10-25 | LAC @ OKC | Spread | LAC +14.5 | +14.5 | +16.5 | ▼ en contra | -2.00 | STEAM | 48 | ✅ W | +0.95 |
| 2026-10-25 | LAC @ OKC | Total | Under 221.5 | 221.5 | 223.5 | ▼ en contra | -2.00 | STEAM | 10 | ✅ W | +0.91 |
| 2026-10-25 | ORL @ NY | ML | NY ML | 72.6% | 70.0% | ▼ en contra | -2.56 | RLM | 94 | ❌ L | -1.00 |
| 2026-10-25 | ORL @ NY | Spread | NY -7.5 | -7.5 | -6.5 | ▼ en contra | -1.00 | INFO | 54 | ❌ L | -1.00 |
| 2026-10-25 | ORL @ NY | Total | Under 225.5 | 225.5 | 224.5 | ▲ a favor | +1.00 | RLM | 17 | ✅ W | +0.89 |
| 2026-10-25 | TOR @ MIN | ML | TOR ML | 45.7% | 40.0% | ▼ en contra | -5.69 | INFO | 19 | ❌ L | -1.00 |
| 2026-10-25 | TOR @ MIN | Spread | TOR +2.5 | +2.5 | +3.5 | ▼ en contra | -1.00 | INFO | 40 | ❌ L | -1.00 |
| 2026-10-25 | TOR @ MIN | Total | Under 231.5 | 231.5 | 228.5 | ▲ a favor | +3.00 | GRADUAL,RLM | 14 | ✅ W | +0.91 |
| 2026-10-25 | IND @ BKN | ML | BKN ML | 33.1% | 32.5% | ▼ en contra | -0.60 | — | 11 | ❌ L | -1.00 |
| 2026-10-25 | IND @ BKN | Spread | BKN +6.5 | +6.5 | +6.5 | = sin mov. | +0.00 | INFO,RLM,STEAM | 53 | ❌ L | -1.00 |
| 2026-10-25 | IND @ BKN | Total | Under 232.5 | 232.5 | 231.5 | ▲ a favor | +1.00 | — | 18 | ❌ L | -1.00 |
| 2026-10-25 | LAL @ UTAH | ML | UTAH ML | 31.5% | 31.5% | = sin mov. | +0.00 | — | 11 | ❌ L | -1.00 |
| 2026-10-25 | LAL @ UTAH | Spread | LAL -6.5 | -6.5 | -6.5 | = sin mov. | -0.00 | — | 69 | ✅ W | +0.91 |
| 2026-10-25 | LAL @ UTAH | Total | Under 235.5 | 235.5 | 237.5 | ▼ en contra | -2.00 | — | 14 | ❌ L | -1.00 |
| 2026-10-24 | GS @ PHX | ML | GS ML | 23.4% | 22.8% | ▼ en contra | -0.56 | — | — | ❌ L | -1.00 |
| 2026-10-24 | GS @ PHX | Spread | GS +9.5 | +9.5 | +9.5 | = sin mov. | -0.00 | — | — | ✅ W | +0.91 |
| 2026-10-24 | GS @ PHX | Total | Over 221.5 | 221.5 | 221.5 | = sin mov. | +0.00 | — | — | ✅ W | +0.89 |
| 2026-10-24 | NO @ DEN | ML | NO ML | 20.4% | 20.4% | = sin mov. | -0.00 | — | — | ❌ L | -1.00 |
| 2026-10-24 | NO @ DEN | Spread | NO +11.5 | +11.5 | +11.5 | = sin mov. | -0.00 | — | — | ✅ W | +0.87 |
| 2026-10-24 | NO @ DEN | Total | Under 239.5 | 239.5 | 239.5 | = sin mov. | -0.00 | — | — | ❌ L | -1.00 |
| 2026-10-24 | HOU @ ATL | ML | HOU ML | 50.4% | 50.4% | = sin mov. | -0.00 | — | — | ✅ W | +0.89 |
| 2026-10-24 | HOU @ ATL | Spread | HOU -1.5 | -1.5 | -1.5 | = sin mov. | -0.00 | — | — | ✅ W | +0.98 |
| 2026-10-24 | HOU @ ATL | Total | Under 227.5 | 227.5 | 227.5 | = sin mov. | -0.00 | — | — | ❌ L | -1.00 |
| 2026-10-24 | SA @ DAL | ML | DAL ML | 13.7% | 13.7% | = sin mov. | +0.00 | — | — | ❌ L | -1.00 |
| 2026-10-24 | SA @ DAL | Spread | DAL +14.5 | +14.5 | +14.5 | = sin mov. | +0.00 | — | — | ❌ L | -1.00 |
| 2026-10-24 | SA @ DAL | Total | Under 229.5 | 229.5 | 229.5 | = sin mov. | -0.00 | — | — | ✅ W | +0.91 |
| 2026-10-24 | WSH @ CHI | ML | CHI ML | 54.3% | 53.2% | ▼ en contra | -1.03 | — | — | ❌ L | -1.00 |
| 2026-10-24 | WSH @ CHI | Spread | CHI -2.5 | -2.5 | -1.5 | ▼ en contra | -1.00 | — | — | ❌ L | -1.00 |
| 2026-10-24 | WSH @ CHI | Total | Under 244.5 | 244.5 | 244.5 | = sin mov. | -0.00 | — | — | ✅ W | +0.91 |
| 2026-10-24 | BKN @ CLE | ML | BKN ML | 20.0% | 20.0% | = sin mov. | -0.00 | — | — | ❌ L | -1.00 |
| 2026-10-24 | BKN @ CLE | Spread | BKN +11.5 | +11.5 | +11.5 | = sin mov. | -0.00 | — | — | ✅ W | +0.89 |
| 2026-10-24 | BKN @ CLE | Total | Under 228.5 | 228.5 | 228.5 | = sin mov. | -0.00 | — | — | ❌ L | -1.00 |
| 2026-10-24 | MIL @ PHI | ML | MIL ML | 17.3% | 16.8% | = sin mov. | -0.45 | — | — | ❌ L | -1.00 |
| 2026-10-24 | MIL @ PHI | Spread | MIL +12.5 | +12.5 | +12.5 | = sin mov. | -0.00 | — | — | ✅ W | +0.89 |
| 2026-10-24 | MIL @ PHI | Total | Under 234.5 | 234.5 | 234.5 | = sin mov. | -0.00 | — | — | ❌ L | -1.00 |
| 2026-10-24 | MIA @ CHA | ML | CHA ML | 40.7% | 38.4% | ▼ en contra | -2.31 | — | — | ✅ W | +1.36 |
| 2026-10-24 | MIA @ CHA | Spread | CHA +4.5 | +4.5 | +4.5 | = sin mov. | +0.00 | — | — | ✅ W | +0.87 |
| 2026-10-24 | MIA @ CHA | Total | Under 228.5 | 228.5 | 227.5 | ▲ a favor | +1.00 | — | — | ✅ W | +0.87 |
| 2026-10-23 | LAC @ LAL | ML | LAC ML | 24.9% | 24.9% | = sin mov. | -0.00 | — | — | ❌ L | -1.00 |
| 2026-10-23 | LAC @ LAL | Spread | LAC +8.5 | +8.5 | +8.5 | = sin mov. | -0.00 | — | — | ✅ W | +0.93 |
| 2026-10-23 | LAC @ LAL | Total | Under 225.5 | 225.5 | 225.5 | = sin mov. | -0.00 | — | — | ❌ L | -1.00 |
| 2026-10-23 | MEM @ GS | ML | GS ML | 59.3% | 59.3% | = sin mov. | +0.00 | — | — | ❌ L | -1.00 |
| 2026-10-23 | MEM @ GS | Spread | GS -3.5 | -3.5 | -4.5 | ▲ a favor | +1.00 | — | — | ❌ L | -1.00 |
| 2026-10-23 | MEM @ GS | Total | Under 236.5 | 236.5 | 236.5 | = sin mov. | -0.00 | — | — | ✅ W | +0.93 |
| 2026-10-23 | POR @ SAC | ML | POR ML | 79.1% | 79.1% | = sin mov. | -0.00 | — | — | ✅ W | +0.21 |
| 2026-10-23 | POR @ SAC | Spread | POR -9.5 | -9.5 | -9.5 | = sin mov. | -0.00 | — | — | ❌ L | -1.00 |
| 2026-10-23 | POR @ SAC | Total | Under 231.5 | 231.5 | 231.5 | = sin mov. | -0.00 | — | — | ❌ L | -1.00 |
| 2026-10-23 | HOU @ SA | ML | HOU ML | 36.9% | 37.8% | ▲ a favor | +0.85 | — | — | ✅ W | +1.60 |
| 2026-10-23 | HOU @ SA | Spread | SA -4.5 | -4.5 | -4.5 | = sin mov. | +0.00 | — | — | ❌ L | -1.00 |
| 2026-10-23 | HOU @ SA | Total | Over 224.5 | 224.5 | 224.5 | = sin mov. | +0.00 | — | — | ❌ L | -1.00 |
| 2026-10-23 | NO @ UTAH | ML | NO ML | 49.6% | 49.6% | = sin mov. | -0.00 | — | — | ❌ L | -1.00 |
| 2026-10-23 | NO @ UTAH | Spread | NO +1.5 | +1.5 | +1.5 | = sin mov. | -0.00 | — | — | ✅ W | +0.85 |
| 2026-10-23 | NO @ UTAH | Total | Under 238.5 | 238.5 | 238.5 | = sin mov. | -0.00 | — | — | ❌ L | -1.00 |
| 2026-10-23 | DET @ MIA | ML | DET ML | 53.2% | 54.3% | ▲ a favor | +1.03 | — | — | ✅ W | +0.80 |
| 2026-10-23 | DET @ MIA | Spread | DET -1.5 | -1.5 | -2.5 | ▲ a favor | +1.00 | — | — | ✅ W | +0.87 |
| 2026-10-23 | DET @ MIA | Total | Under 234.5 | 234.5 | 235.5 | ▼ en contra | -1.00 | — | — | ❌ L | -1.00 |
| 2026-10-23 | ATL @ CHA | ML | CHA ML | 43.7% | 43.7% | = sin mov. | +0.00 | — | — | ❌ L | -1.00 |
| 2026-10-23 | ATL @ CHA | Spread | CHA +2.5 | +2.5 | +2.5 | = sin mov. | +0.00 | — | — | ❌ L | -1.00 |
| 2026-10-23 | ATL @ CHA | Total | Under 226.5 | 226.5 | 226.5 | = sin mov. | -0.00 | — | — | ✅ W | +0.91 |
| 2026-10-23 | DAL @ IND | ML | IND ML | 69.6% | 69.6% | = sin mov. | +0.00 | — | — | ❌ L | -1.00 |
| 2026-10-23 | DAL @ IND | Spread | IND -7.5 | -7.5 | -7.5 | = sin mov. | +0.00 | — | — | ❌ L | -1.00 |
| 2026-10-23 | DAL @ IND | Total | Over 239.5 | 239.5 | 241.5 | ▲ a favor | +2.00 | — | — | ❌ L | -1.00 |
| 2026-10-23 | MIN @ ORL | ML | ORL ML | 51.7% | 52.6% | ▲ a favor | +0.87 | — | — | ❌ L | -1.00 |
| 2026-10-23 | MIN @ ORL | Spread | ORL -1.5 | -1.5 | -1.5 | = sin mov. | +0.00 | — | — | ❌ L | -1.00 |
| 2026-10-23 | MIN @ ORL | Total | Under 234.5 | 234.5 | 234.5 | = sin mov. | -0.00 | — | — | ✅ W | +0.89 |
| 2026-10-23 | NY @ BOS | ML | NY ML | 43.7% | 42.8% | ▼ en contra | -0.86 | — | — | ❌ L | -1.00 |
| 2026-10-23 | NY @ BOS | Spread | NY +2.5 | +2.5 | +2.5 | = sin mov. | -0.00 | — | — | ❌ L | -1.00 |
| 2026-10-23 | NY @ BOS | Total | Over 220.5 | 220.5 | 220.5 | = sin mov. | +0.00 | — | — | ❌ L | -1.00 |
| 2026-10-23 | TOR @ WSH | ML | TOR ML | 74.1% | 74.1% | = sin mov. | -0.00 | — | — | ✅ W | +0.29 |
| 2026-10-23 | TOR @ WSH | Spread | TOR -9.5 | -9.5 | -9.5 | = sin mov. | -0.00 | — | — | ✅ W | +0.98 |
| 2026-10-23 | TOR @ WSH | Total | Under 236.5 | 236.5 | 236.5 | = sin mov. | -0.00 | — | — | ✅ W | +0.89 |
