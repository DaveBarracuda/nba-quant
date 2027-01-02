# Ledger de picks del modelo
_Actualizado: 2027-01-02 05:30 UTC · un pick por partido y mercado (primer snapshot del modelo, con la línea del NBA Odds Tracker en ese momento)._

Picks del workflow de GitHub *Ejecutar modelo* (líneas de ESPN): [github/LEDGER.md](github/LEDGER.md)

**Mercado vs modelo:** ▲ *a favor* = la línea de cierre se movió hacia el número del modelo (CLV positivo); ▼ *en contra* = se alejó; umbral 0.25 pts en spread/total y 0.5 pp de probabilidad en ML. CLV en puntos (spread/total) o en pp de probabilidad sin vig (ML). Spread y total se califican contra la línea del pick a −110; ML al precio del pick.

## Récord

| Grupo | Valor | Picks | Calificados | Récord | WR | Unidades | ROI | CLV medio |
|---|---|---|---|---|---|---|---|---|
| GENERAL | todos | 1452 | 1452 | 712-740-0 | 49.0% | -58.54 | -4.0% | +0.035 |
| mercado | ml | 484 | 484 | 209-275-0 | 43.2% | -49.60 | -10.2% | +0.002 |
| mercado | spread | 484 | 484 | 238-246-0 | 49.2% | -31.01 | -6.4% | +0.227 |
| mercado | total | 484 | 484 | 265-219-0 | 54.8% | +22.07 | +4.6% | -0.121 |
| movimiento | a favor | 195 | 195 | 110-85-0 | 56.4% | +17.40 | +8.9% | +1.093 |
| movimiento | en contra | 166 | 166 | 61-105-0 | 36.7% | -47.64 | -28.7% | -1.186 |
| movimiento | pendiente | 992 | 992 | 487-505-0 | 49.1% | -38.88 | -3.9% | — |
| movimiento | sin movimiento | 99 | 99 | 54-45-0 | 54.5% | +10.57 | +10.7% | +0.000 |
| mercado × movimiento | ml · a favor | 70 | 70 | 42-28-0 | 60.0% | +13.27 | +19.0% | +0.030 |
| mercado × movimiento | ml · en contra | 63 | 63 | 19-44-0 | 30.2% | -25.06 | -39.8% | -0.029 |
| mercado × movimiento | ml · pendiente | 335 | 335 | 141-194-0 | 42.1% | -41.54 | -12.4% | — |
| mercado × movimiento | ml · sin movimiento | 16 | 16 | 7-9-0 | 43.8% | +3.74 | +23.4% | +0.000 |
| mercado × movimiento | spread · a favor | 61 | 61 | 32-29-0 | 52.5% | -0.57 | -0.9% | +1.672 |
| mercado × movimiento | spread · en contra | 38 | 38 | 12-26-0 | 31.6% | -15.05 | -39.6% | -1.763 |
| mercado × movimiento | spread · pendiente | 330 | 330 | 163-167-0 | 49.4% | -19.73 | -6.0% | — |
| mercado × movimiento | spread · sin movimiento | 55 | 55 | 31-24-0 | 56.4% | +4.33 | +7.9% | +0.000 |
| mercado × movimiento | total · a favor | 64 | 64 | 36-28-0 | 56.2% | +4.70 | +7.4% | +1.703 |
| mercado × movimiento | total · en contra | 65 | 65 | 30-35-0 | 46.2% | -7.53 | -11.6% | -1.969 |
| mercado × movimiento | total · pendiente | 327 | 327 | 183-144-0 | 56.0% | +22.40 | +6.8% | — |
| mercado × movimiento | total · sin movimiento | 28 | 28 | 16-12-0 | 57.1% | +2.50 | +8.9% | +0.000 |

## CLV y movimiento del mercado hacia el modelo

_% hacia el modelo = picks en que la línea se movió a favor ÷ picks con movimiento (sin contar "sin movimiento"); 50% es lo esperado por azar y `p (azar)` es la probabilidad de ver ese % o más si la línea se moviera al azar. CLV medio por pick con cierre conocido, con su intervalo de confianza del 95%: si el intervalo no incluye 0, el CLV es distinguible del azar._

| Mercado | Con cierre | ▲ a favor | ▼ en contra | % hacia el modelo | p (azar) | CLV medio | IC 95% |
|---|---|---|---|---|---|---|---|
| Spread | 154 | 61 | 38 | 61.6% | 0.013 | +0.23 pts | [-0.03, +0.49] |
| Total | 157 | 64 | 65 | 49.6% | 0.570 | -0.12 pts | [-0.42, +0.18] |
| ML | 149 | 70 | 63 | 52.6% | 0.302 | +0.16 pp | [-0.44, +0.76] |
| **Todos** | 460 | 195 | 166 | 54.0% | 0.070 | — | — |

## Picks

| Fecha | Partido | Mercado | Pick | Línea pick | Cierre | Mercado vs modelo | CLV | Alertas | % público en pick | Resultado | Unidades |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2027-01-01 | BOS @ UTAH | ML | BOS ML | 74.0% | 74.0% | = sin mov. | -0.00 | — | 96 | ✅ W | +0.30 |
| 2027-01-01 | BOS @ UTAH | Spread | BOS -8.5 | -8.5 | -8.5 | = sin mov. | -0.00 | — | 71 | ✅ W | +0.90 |
| 2027-01-01 | BOS @ UTAH | Total | Over 225.5 | 225.5 | 223.5 | ▼ en contra | -2.00 | RLM | 80 | ✅ W | +0.93 |
| 2027-01-01 | DAL @ HOU | ML | DAL ML | 14.0% | 15.2% | ▲ a favor | +1.22 | RLM | 15 | ✅ W | +5.85 |
| 2027-01-01 | DAL @ HOU | Spread | DAL +14.5 | +14.5 | +13.5 | ▲ a favor | +1.00 | — | 54 | ✅ W | +0.94 |
| 2027-01-01 | DAL @ HOU | Total | Over 220.5 | 220.5 | 219.5 | ▼ en contra | -1.00 | RLM | 83 | ❌ L | -1.00 |
| 2027-01-01 | PHI @ MIL | ML | MIL ML | 17.6% | 18.8% | ▲ a favor | +1.23 | — | 3 | ❌ L | -1.00 |
| 2027-01-01 | PHI @ MIL | Spread | MIL +11.5 | +11.5 | +12.5 | ▼ en contra | -1.00 | — | 29 | ❌ L | -1.00 |
| 2027-01-01 | PHI @ MIL | Total | Over 226.5 | 226.5 | 229.5 | ▲ a favor | +3.00 | — | 67 | ❌ L | -1.00 |
| 2027-01-01 | LAC @ TOR | ML | LAC ML | 26.5% | 23.9% | ▼ en contra | -2.63 | — | 9 | ❌ L | -1.00 |
| 2027-01-01 | LAC @ TOR | Spread | LAC +8.5 | +8.5 | +9.5 | ▼ en contra | -1.00 | OFF_MARKET | 44 | ❌ L | -1.00 |
| 2027-01-01 | LAC @ TOR | Total | Over 217.5 | 217.5 | 217.5 | = sin mov. | +0.00 | — | 76 | ✅ W | +0.91 |
| 2027-01-01 | ORL @ DET | ML | ORL ML | 31.7% | 30.8% | ▼ en contra | -0.94 | — | 13 | ❌ L | -1.00 |
| 2027-01-01 | ORL @ DET | Spread | ORL +7.5 | +7.5 | +6.5 | ▲ a favor | +1.00 | — | 39 | ❌ L | -1.00 |
| 2027-01-01 | ORL @ DET | Total | Over 211.5 | 211.5 | 213.5 | ▲ a favor | +2.00 | — | 81 | ✅ W | +0.93 |
| 2027-01-01 | SA @ WSH | ML | SA ML | 84.6% | 80.9% | ▼ en contra | -3.63 | RLM | 96 | ✅ W | +0.14 |
| 2027-01-01 | SA @ WSH | Spread | SA -12.5 | -12.5 | -12.5 | = sin mov. | -0.00 | RLM | 79 | ✅ W | +0.87 |
| 2027-01-01 | SA @ WSH | Total | Under 218.5 | 218.5 | 216.5 | ▲ a favor | +2.00 | RLM | 14 | ❌ L | -1.00 |
| 2026-12-31 | NY @ PHX | ML | PHX ML | 46.5% | 54.3% | ▲ a favor | +7.73 | RLM | 35 | ✅ W | +1.06 |
| 2026-12-31 | NY @ PHX | Spread | PHX +2.5 | +2.5 | -1.5 | ▲ a favor | +4.00 | — | 46 | ✅ W | +0.87 |
| 2026-12-31 | NY @ PHX | Total | Over 213.5 | 213.5 | 211.5 | ▼ en contra | -2.00 | — | 82 | ✅ W | +0.91 |
| 2026-12-31 | LAL @ NO | ML | NO ML | 17.6% | 19.3% | ▲ a favor | +1.69 | RLM | 3 | ❌ L | -1.00 |
| 2026-12-31 | LAL @ NO | Spread | NO +12.5 | +12.5 | +10.5 | ▲ a favor | +2.00 | OFF_MARKET,RLM | 26 | ✅ W | +0.88 |
| 2026-12-31 | LAL @ NO | Total | Under 226.5 | 226.5 | 226.5 | = sin mov. | -0.00 | RLM | 32 | ❌ L | -1.00 |
| 2026-12-31 | MIA @ OKC | ML | OKC ML | 55.5% | 54.3% | ▼ en contra | -1.25 | — | 69 | ✅ W | +0.73 |
| 2026-12-31 | MIA @ OKC | Spread | OKC -2.5 | -2.5 | -2.5 | = sin mov. | +0.00 | — | 58 | ✅ W | +0.87 |
| 2026-12-31 | MIA @ OKC | Total | Over 230.5 | 230.5 | 226.5 | ▼ en contra | -4.00 | RLM | 69 | ❌ L | -1.00 |
| 2026-12-31 | BKN @ SAC | ML | BKN ML | 61.3% | 63.7% | ▲ a favor | +2.39 | — | 89 | ✅ W | +0.57 |
| 2026-12-31 | BKN @ SAC | Spread | BKN -4.5 | -4.5 | -4.5 | = sin mov. | -0.00 | OFF_MARKET | 75 | ✅ W | +0.95 |
| 2026-12-31 | BKN @ SAC | Total | Under 225.5 | 225.5 | 224.5 | ▲ a favor | +1.00 | — | 46 | ❌ L | -1.00 |
| 2026-12-31 | DEN @ MIN | ML | DEN ML | 51.0% | 53.2% | ▲ a favor | +2.25 | — | 59 | ✅ W | +0.88 |
| 2026-12-31 | DEN @ MIN | Spread | MIN +1.5 | +1.5 | +1.5 | = sin mov. | +0.00 | OFF_MARKET | 49 | ❌ L | -1.00 |
| 2026-12-31 | DEN @ MIN | Total | Under 229.5 | 229.5 | 230.5 | ▼ en contra | -1.00 | — | 59 | ❌ L | -1.00 |
| 2026-12-31 | LAC @ CLE | ML | LAC ML | 19.0% | — | … pendiente | — | — | 5 | ❌ L | -1.00 |
| 2026-12-31 | LAC @ CLE | Spread | LAC +11.5 | +11.5 | — | … pendiente | — | — | 43 | ❌ L | -1.00 |
| 2026-12-31 | LAC @ CLE | Total | Over 229.5 | 229.5 | 229.5 | = sin mov. | +0.00 | — | 44 | ✅ W | +0.91 |
| 2026-12-31 | MIL @ ATL | ML | ATL ML | 77.8% | 79.1% | ▲ a favor | +1.25 | — | 96 | ✅ W | +0.23 |
| 2026-12-31 | MIL @ ATL | Spread | ATL -9.5 | -9.5 | -10.5 | ▲ a favor | +1.00 | — | 75 | ✅ W | +0.94 |
| 2026-12-31 | MIL @ ATL | Total | Under 228.5 | 228.5 | 229.5 | ▼ en contra | -1.00 | RLM | 60 | ❌ L | -1.00 |
| 2026-12-31 | ORL @ IND | ML | IND ML | 55.8% | 54.1% | ▼ en contra | -1.72 | RLM | 76 | ❌ L | -1.00 |
| 2026-12-31 | ORL @ IND | Spread | IND -2.5 | -2.5 | -2.5 | = sin mov. | +0.00 | RLM | 68 | ❌ L | -1.00 |
| 2026-12-31 | ORL @ IND | Total | Over 218.5 | 218.5 | 217.5 | ▼ en contra | -1.00 | RLM | 67 | ✅ W | +0.94 |
| 2026-12-31 | SA @ CHA | ML | CHA ML | 24.7% | 24.3% | = sin mov. | -0.38 | — | 8 | ❌ L | -1.00 |
| 2026-12-31 | SA @ CHA | Spread | CHA +9.5 | +9.5 | +8.5 | ▲ a favor | +1.00 | — | 45 | ❌ L | -1.00 |
| 2026-12-31 | SA @ CHA | Total | Over 209.5 | 209.5 | 204.5 | ▼ en contra | -5.00 | RLM | 78 | ❌ L | -1.00 |
| 2026-12-30 | HOU @ GS | ML | HOU ML | 71.3% | 62.3% | ▼ en contra | -8.92 | RLM | 84 | ❌ L | -1.00 |
| 2026-12-30 | HOU @ GS | Spread | HOU -7.5 | -7.5 | -4.5 | ▼ en contra | -3.00 | RLM | 63 | ❌ L | -1.00 |
| 2026-12-30 | HOU @ GS | Total | Over 221.5 | 221.5 | 219.5 | ▼ en contra | -2.00 | — | 75 | ❌ L | -1.00 |
| 2026-12-30 | NY @ UTAH | ML | UTAH ML | 35.7% | — | … pendiente | — | — | 11 | ❌ L | -1.00 |
| 2026-12-30 | NY @ UTAH | Spread | NY -4.5 | -4.5 | -5.5 | ▲ a favor | +1.00 | — | 67 | ❌ L | -1.00 |
| 2026-12-30 | NY @ UTAH | Total | Under 226.5 | 226.5 | 224.5 | ▲ a favor | +2.00 | RLM | 38 | ✅ W | +0.91 |
| 2026-12-30 | PHI @ PHX | ML | PHI ML | 42.6% | 39.2% | ▼ en contra | -3.39 | — | 63 | ❌ L | -1.00 |
| 2026-12-30 | PHI @ PHX | Spread | PHI +3.5 | +3.5 | +4.5 | ▼ en contra | -1.00 | — | 78 | ❌ L | -1.00 |
| 2026-12-30 | PHI @ PHX | Total | Over 219.5 | 219.5 | 221.5 | ▲ a favor | +2.00 | — | 71 | ✅ W | +0.92 |
| 2026-12-30 | BOS @ CHI | ML | CHI ML | 18.4% | 17.6% | ▼ en contra | -0.74 | — | 8 | ❌ L | -1.00 |
| 2026-12-30 | BOS @ CHI | Spread | BOS -12.5 | -12.5 | -12.5 | = sin mov. | -0.00 | — | 47 | ✅ W | +0.96 |
| 2026-12-30 | BOS @ CHI | Total | Under 226.5 | 226.5 | 225.5 | ▲ a favor | +1.00 | — | 25 | ✅ W | +0.88 |
| 2026-12-30 | WSH @ TOR | ML | WSH ML | 28.4% | 27.3% | ▼ en contra | -1.11 | — | 14 | ❌ L | -1.00 |
| 2026-12-30 | WSH @ TOR | Spread | WSH +7.5 | +7.5 | +8.5 | ▼ en contra | -1.00 | — | 51 | ❌ L | -1.00 |
| 2026-12-30 | WSH @ TOR | Total | Under 219.5 | 219.5 | 217.5 | ▲ a favor | +2.00 | RLM | 36 | ✅ W | +0.93 |
| 2026-12-30 | NO @ DET | ML | DET ML | 75.7% | 76.7% | ▲ a favor | +1.06 | — | 94 | ✅ W | +0.27 |
| 2026-12-30 | NO @ DET | Spread | DET -9.5 | -9.5 | -9.5 | = sin mov. | +0.00 | — | 57 | ✅ W | +0.97 |
| 2026-12-30 | NO @ DET | Total | Under 219.5 | 219.5 | 217.5 | ▲ a favor | +2.00 | — | 42 | ✅ W | +0.95 |
| 2026-12-29 | HOU @ LAL | ML | HOU ML | 57.1% | 57.3% | = sin mov. | +0.18 | OFF_MARKET | 47 | ❌ L | -1.00 |
| 2026-12-29 | HOU @ LAL | Spread | LAL +3.5 | +3.5 | +3.5 | = sin mov. | +0.00 | OFF_MARKET | 46 | ✅ W | +0.85 |
| 2026-12-29 | HOU @ LAL | Total | Over 225.5 | 225.5 | 223.5 | ▼ en contra | -2.00 | RLM | 73 | ✅ W | +0.87 |
| 2026-12-29 | BKN @ POR | ML | BKN ML | 31.4% | 24.8% | ▼ en contra | -6.54 | — | 11 | ❌ L | -1.00 |
| 2026-12-29 | BKN @ POR | Spread | BKN +6.5 | +6.5 | +9.5 | ▼ en contra | -3.00 | OFF_MARKET | 51 | ❌ L | -1.00 |
| 2026-12-29 | BKN @ POR | Total | Under 221.5 | 221.5 | 223.5 | ▼ en contra | -2.00 | — | 38 | ❌ L | -1.00 |
| 2026-12-29 | PHI @ SAC | ML | SAC ML | 25.6% | 24.9% | ▼ en contra | -0.73 | — | 3 | ❌ L | -1.00 |
| 2026-12-29 | PHI @ SAC | Spread | SAC +8.5 | +8.5 | +8.5 | = sin mov. | +0.00 | — | 25 | ❌ L | -1.00 |
| 2026-12-29 | PHI @ SAC | Total | Over 227.5 | 227.5 | 227.5 | = sin mov. | +0.00 | — | 63 | ❌ L | -1.00 |
| 2026-12-29 | MIA @ DAL | ML | DAL ML | 48.2% | 45.7% | ▼ en contra | -2.51 | — | 40 | ✅ W | +0.99 |
| 2026-12-29 | MIA @ DAL | Spread | DAL +1.5 | +1.5 | +2.5 | ▼ en contra | -1.00 | OFF_MARKET | 48 | ✅ W | +0.90 |
| 2026-12-29 | MIA @ DAL | Total | Over 232.5 | 232.5 | 230.5 | ▼ en contra | -2.00 | — | 64 | ❌ L | -1.00 |
| 2026-12-29 | MIL @ OKC | ML | MIL ML | 17.5% | 16.9% | ▼ en contra | -0.55 | — | 5 | ❌ L | -1.00 |
| 2026-12-29 | MIL @ OKC | Spread | OKC -12.5 | -12.5 | -12.5 | = sin mov. | +0.00 | — | 68 | ❌ L | -1.00 |
| 2026-12-29 | MIL @ OKC | Total | Over 224.5 | 224.5 | 226.5 | ▲ a favor | +2.00 | — | 62 | ❌ L | -1.00 |
| 2026-12-29 | SA @ MEM | ML | MEM ML | 37.8% | 30.0% | ▼ en contra | -7.77 | RLM | 9 | ❌ L | -1.00 |
| 2026-12-29 | SA @ MEM | Spread | MEM +4.5 | +4.5 | +6.5 | ▼ en contra | -2.00 | OFF_MARKET,RLM | 23 | ❌ L | -1.00 |
| 2026-12-29 | SA @ MEM | Total | Under 217.5 | 217.5 | 218.5 | ▼ en contra | -1.00 | — | 25 | ❌ L | -1.00 |
| 2026-12-29 | CHI @ ATL | ML | CHI ML | 35.6% | 34.3% | ▼ en contra | -1.25 | — | 27 | ❌ L | -1.00 |
| 2026-12-29 | CHI @ ATL | Spread | CHI +5.5 | +5.5 | +5.5 | = sin mov. | -0.00 | — | 52 | ✅ W | +0.88 |
| 2026-12-29 | CHI @ ATL | Total | Under 232.5 | 232.5 | 233.5 | ▼ en contra | -1.00 | — | 48 | ✅ W | +0.95 |
| 2026-12-29 | LAC @ IND | ML | IND ML | 70.5% | 76.6% | ▲ a favor | +6.08 | — | 90 | ✅ W | +0.36 |
| 2026-12-29 | LAC @ IND | Spread | IND -6.5 | -6.5 | -9.5 | ▲ a favor | +3.00 | OFF_MARKET | 59 | ❌ L | -1.00 |
| 2026-12-29 | LAC @ IND | Total | Under 224.5 | 224.5 | 221.5 | ▲ a favor | +3.00 | RLM | 28 | ❌ L | -1.00 |
| 2026-12-29 | ORL @ CHA | ML | CHA ML | 51.3% | 51.8% | = sin mov. | +0.44 | — | 57 | ✅ W | +0.87 |
| 2026-12-29 | ORL @ CHA | Spread | CHA -1.5 | -1.5 | -1.5 | = sin mov. | +0.00 | — | 64 | ✅ W | +0.96 |
| 2026-12-29 | ORL @ CHA | Total | Over 204.5 | 204.5 | 202.5 | ▼ en contra | -2.00 | RLM | 86 | ❌ L | -1.00 |
| 2026-12-28 | MIN @ DEN | ML | DEN ML | 63.5% | 68.6% | ▲ a favor | +5.09 | — | 83 | ❌ L | -1.00 |
| 2026-12-28 | MIN @ DEN | Spread | DEN -4.5 | -4.5 | -6.5 | ▲ a favor | +2.00 | OFF_MARKET | 68 | ❌ L | -1.00 |
| 2026-12-28 | MIN @ DEN | Total | Under 229.5 | 229.5 | 230.5 | ▼ en contra | -1.00 | — | 46 | ✅ W | +0.91 |
| 2026-12-28 | GS @ PHX | ML | GS ML | 23.2% | 24.3% | ▲ a favor | +1.06 | — | 23 | ❌ L | -1.00 |
| 2026-12-28 | GS @ PHX | Spread | GS +9.5 | +9.5 | +9.5 | = sin mov. | -0.00 | OFF_MARKET | 47 | ✅ W | +0.96 |
| 2026-12-28 | GS @ PHX | Total | Over 218.5 | 218.5 | 219.5 | ▲ a favor | +1.00 | OFF_MARKET | 61 | ❌ L | -1.00 |
| 2026-12-28 | CLE @ BOS | ML | BOS ML | 76.6% | 77.1% | = sin mov. | +0.44 | — | 89 | ✅ W | +0.25 |
| 2026-12-28 | CLE @ BOS | Spread | BOS -10.5 | -10.5 | -10.5 | = sin mov. | +0.00 | — | 53 | ✅ W | +0.95 |
| 2026-12-28 | CLE @ BOS | Total | Over 222.5 | 222.5 | 221.5 | ▼ en contra | -1.00 | RLM | 65 | ✅ W | +0.90 |
| 2026-12-28 | NO @ TOR | ML | NO ML | 37.7% | 39.2% | ▲ a favor | +1.47 | RLM | 16 | ❌ L | -1.00 |
| 2026-12-28 | NO @ TOR | Spread | NO +4.5 | +4.5 | +4.5 | = sin mov. | -0.00 | RLM | 40 | ❌ L | -1.00 |
| 2026-12-28 | NO @ TOR | Total | Under 223.5 | 223.5 | 222.5 | ▲ a favor | +1.00 | — | 44 | ✅ W | +0.92 |
| 2026-12-27 | MEM @ LAL | ML | MEM ML | 45.5% | 46.8% | ▲ a favor | +1.32 | RLM | 21 | ❌ L | -1.00 |
| 2026-12-27 | MEM @ LAL | Spread | MEM +2.5 | +2.5 | +1.5 | ▲ a favor | +1.00 | OFF_MARKET | 60 | ❌ L | -1.00 |
| 2026-12-27 | MEM @ LAL | Total | Over 221.5 | 221.5 | 223.5 | ▲ a favor | +2.00 | GRADUAL | 68 | ❌ L | -1.00 |
| 2026-12-27 | PHI @ LAC | ML | LAC ML | 25.4% | 20.4% | ▼ en contra | -4.91 | — | 4 | ❌ L | -1.00 |
| 2026-12-27 | PHI @ LAC | Spread | LAC +8.5 | +8.5 | +11.5 | ▼ en contra | -3.00 | OFF_MARKET | 32 | ✅ W | +0.91 |
| 2026-12-27 | PHI @ LAC | Total | Under 221.5 | 221.5 | 220.5 | ▲ a favor | +1.00 | — | 29 | ❌ L | -1.00 |
| 2026-12-27 | MIN @ GS | ML | GS ML | 47.1% | 51.0% | ▲ a favor | +3.94 | GRADUAL | 47 | ✅ W | +1.04 |
| 2026-12-27 | MIN @ GS | Spread | GS +1.5 | +1.5 | -1.5 | ▲ a favor | +3.00 | OFF_MARKET | 58 | ✅ W | +0.90 |
| 2026-12-27 | MIN @ GS | Total | Over 225.5 | 225.5 | 229.5 | ▲ a favor | +4.00 | — | 64 | ❌ L | -1.00 |
| 2026-12-27 | IND @ DEN | ML | IND ML | 23.0% | 19.4% | ▼ en contra | -3.61 | GRADUAL | 7 | ❌ L | -1.00 |
| 2026-12-27 | IND @ DEN | Spread | IND +9.5 | +9.5 | +11.5 | ▼ en contra | -2.00 | OFF_MARKET | 51 | ❌ L | -1.00 |
| 2026-12-27 | IND @ DEN | Total | Under 232.5 | 232.5 | 231.5 | ▲ a favor | +1.00 | — | 49 | ✅ W | +0.88 |
| 2026-12-27 | ATL @ SA | ML | ATL ML | 33.3% | 40.0% | ▲ a favor | +6.69 | RLM | 8 | ❌ L | -1.00 |
| 2026-12-27 | ATL @ SA | Spread | ATL +5.5 | +5.5 | +3.5 | ▲ a favor | +2.00 | RLM | 40 | ❌ L | -1.00 |
| 2026-12-27 | ATL @ SA | Total | Under 220.5 | 220.5 | 218.5 | ▲ a favor | +2.00 | — | 35 | ❌ L | -1.00 |
| 2026-12-27 | POR @ DET | ML | DET ML | 57.7% | 53.2% | ▼ en contra | -4.57 | RLM | 72 | ✅ W | +0.66 |
| 2026-12-27 | POR @ DET | Spread | DET -3.5 | -3.5 | -1.5 | ▼ en contra | -2.00 | OFF_MARKET,RLM | 61 | ✅ W | +0.95 |
| 2026-12-27 | POR @ DET | Total | Under 217.5 | 217.5 | 218.5 | ▼ en contra | -1.00 | — | 38 | ✅ W | +0.91 |
| 2026-12-27 | BKN @ NY | ML | BKN ML | 19.4% | 22.2% | ▲ a favor | +2.83 | — | 8 | ❌ L | -1.00 |
| 2026-12-27 | BKN @ NY | Spread | BKN +11.5 | +11.5 | +10.5 | ▲ a favor | +1.00 | — | 57 | ✅ W | +0.89 |
| 2026-12-27 | BKN @ NY | Total | Under 213.5 | 213.5 | 212.5 | ▲ a favor | +1.00 | RLM | 34 | ❌ L | -1.00 |
| 2026-12-27 | CHA @ MIA | ML | CHA ML | 24.0% | 22.8% | ▼ en contra | -1.13 | — | 9 | ✅ W | +3.01 |
| 2026-12-27 | CHA @ MIA | Spread | CHA +9.5 | +9.5 | +10.5 | ▼ en contra | -1.00 | — | 53 | ✅ W | +0.91 |
| 2026-12-27 | CHA @ MIA | Total | Over 219.5 | 219.5 | 216.5 | ▼ en contra | -3.00 | RLM | 67 | ✅ W | +0.93 |
| 2026-12-27 | MIL @ ORL | ML | ORL ML | 71.9% | 73.5% | ▲ a favor | +1.55 | — | 95 | ✅ W | +0.34 |
| 2026-12-27 | MIL @ ORL | Spread | ORL -7.5 | -7.5 | -8.5 | ▲ a favor | +1.00 | — | 74 | ✅ W | +0.88 |
| 2026-12-27 | MIL @ ORL | Total | Under 220.5 | 220.5 | 221.5 | ▼ en contra | -1.00 | — | 42 | ✅ W | +0.89 |
| 2026-12-27 | UTAH @ SAC | ML | SAC ML | 44.9% | 42.9% | ▼ en contra | -2.07 | — | 20 | ❌ L | -1.00 |
| 2026-12-27 | UTAH @ SAC | Spread | SAC +2.5 | +2.5 | +2.5 | = sin mov. | +0.00 | — | 25 | ❌ L | -1.00 |
| 2026-12-27 | UTAH @ SAC | Total | Under 234.5 | 234.5 | 234.5 | = sin mov. | -0.00 | — | 59 | ❌ L | -1.00 |
| 2026-12-27 | WSH @ CLE | ML | WSH ML | 19.6% | 23.3% | ▲ a favor | +3.61 | RLM | 9 | ❌ L | -1.00 |
| 2026-12-27 | WSH @ CLE | Spread | WSH +11.5 | +11.5 | +10.5 | ▲ a favor | +1.00 | — | 57 | ❌ L | -1.00 |
| 2026-12-27 | WSH @ CLE | Total | Over 228.5 | 228.5 | 227.5 | ▼ en contra | -1.00 | — | 63 | ❌ L | -1.00 |
| 2026-12-27 | OKC @ HOU | ML | HOU ML | 87.5% | 89.2% | ▲ a favor | +1.67 | — | 86 | ❌ L | -1.00 |
| 2026-12-27 | OKC @ HOU | Spread | HOU -16.5 | -16.5 | -17.5 | ▲ a favor | +1.00 | — | 46 | ❌ L | -1.00 |
| 2026-12-27 | OKC @ HOU | Total | Over 218.5 | 218.5 | 219.5 | ▲ a favor | +1.00 | RLM | 78 | ✅ W | +0.93 |
| 2026-12-26 | MEM @ LAC | ML | LAC ML | 24.9% | 23.4% | ▼ en contra | -1.51 | — | 10 | ❌ L | -1.00 |
| 2026-12-26 | MEM @ LAC | Spread | MEM -8.5 | -8.5 | -9.5 | ▲ a favor | +1.00 | — | 56 | ✅ W | +0.89 |
| 2026-12-26 | MEM @ LAC | Total | Under 219.5 | 219.5 | 222.5 | ▼ en contra | -3.00 | — | 36 | ❌ L | -1.00 |
| 2026-12-26 | DET @ CHI | ML | DET ML | 60.9% | 63.2% | ▲ a favor | +2.26 | GRADUAL | 71 | ✅ W | +0.58 |
| 2026-12-26 | DET @ CHI | Spread | DET -4.5 | -4.5 | -4.5 | = sin mov. | -0.00 | — | 46 | ✅ W | +0.97 |
| 2026-12-26 | DET @ CHI | Total | Over 224.5 | 224.5 | 225.5 | ▲ a favor | +1.00 | RLM | 65 | ❌ L | -1.00 |
| 2026-12-26 | PHX @ DAL | ML | DAL ML | 58.4% | 57.0% | ▼ en contra | -1.44 | RLM | 81 | ✅ W | +0.65 |
| 2026-12-26 | PHX @ DAL | Spread | DAL -3.5 | -3.5 | -2.5 | ▼ en contra | -1.00 | RLM | 74 | ✅ W | +0.95 |
| 2026-12-26 | PHX @ DAL | Total | Over 221.5 | 221.5 | 220.5 | ▼ en contra | -1.00 | RLM | 73 | ✅ W | +0.88 |
| 2026-12-26 | TOR @ ORL | ML | ORL ML | 60.0% | 61.5% | ▲ a favor | +1.53 | — | 82 | ✅ W | +0.60 |
| 2026-12-26 | TOR @ ORL | Spread | ORL -3.5 | -3.5 | -4.5 | ▲ a favor | +1.00 | OFF_MARKET | 72 | ✅ W | +0.87 |
| 2026-12-26 | TOR @ ORL | Total | Over 216.5 | 216.5 | 215.5 | ▼ en contra | -1.00 | — | 72 | ❌ L | -1.00 |
| 2026-12-26 | NO @ BKN | ML | BKN ML | 55.1% | 54.3% | ▼ en contra | -0.87 | RLM | 70 | ✅ W | +0.74 |
| 2026-12-26 | NO @ BKN | Spread | BKN -2.5 | -2.5 | — | … pendiente | — | OFF_MARKET | 66 | ✅ W | +0.94 |
| 2026-12-26 | NO @ BKN | Total | Under 225.5 | 225.5 | 223.5 | ▲ a favor | +2.00 | OFF_MARKET | 48 | ✅ W | +0.89 |
| 2026-12-26 | IND @ UTAH | ML | IND ML | 57.3% | — | … pendiente | — | — | 78 | ✅ W | +0.68 |
| 2026-12-26 | IND @ UTAH | Spread | IND -2.5 | -2.5 | — | … pendiente | — | OFF_MARKET | 68 | ✅ W | +0.85 |
| 2026-12-26 | IND @ UTAH | Total | Under 233.5 | 233.5 | 232.5 | ▲ a favor | +1.00 | — | 47 | ✅ W | +0.88 |
| 2026-12-26 | CHA @ ATL | ML | ATL ML | 65.6% | — | … pendiente | — | — | 88 | ❌ L | -1.00 |
| 2026-12-26 | CHA @ ATL | Spread | ATL -5.5 | -5.5 | -5.5 | = sin mov. | +0.00 | — | 64 | ❌ L | -1.00 |
| 2026-12-26 | CHA @ ATL | Total | Over 214.5 | 214.5 | 211.5 | ▼ en contra | -3.00 | RLM | 66 | ✅ W | +0.91 |
| 2026-12-26 | POR @ WSH | ML | WSH ML | 32.5% | — | … pendiente | — | — | 17 | ✅ W | +1.96 |
| 2026-12-26 | POR @ WSH | Spread | WSH +6.5 | +6.5 | — | … pendiente | — | — | 38 | ✅ W | +0.86 |
| 2026-12-26 | POR @ WSH | Total | Under 222.5 | 222.5 | — | … pendiente | — | — | 49 | ❌ L | -1.00 |
| 2026-12-25 | DEN @ GS | ML | GS ML | 44.6% | 37.7% | ▼ en contra | -6.93 | — | 28 | ❌ L | -1.00 |
| 2026-12-25 | DEN @ GS | Spread | GS +2.5 | +2.5 | +4.5 | ▼ en contra | -2.00 | OFF_MARKET | 38 | ❌ L | -1.00 |
| 2026-12-25 | DEN @ GS | Total | Under 235.5 | 235.5 | 235.5 | = sin mov. | -0.00 | OFF_MARKET,RLM | 38 | ✅ W | +0.93 |
| 2026-12-25 | OKC @ MIN | ML | MIN ML | 65.5% | 62.3% | ▼ en contra | -3.11 | GRADUAL,OFF_MARKET,RLM | 54 | ❌ L | -1.00 |
| 2026-12-25 | OKC @ MIN | Spread | MIN -5.5 | -5.5 | -4.5 | ▼ en contra | -1.00 | — | 62 | ❌ L | -1.00 |
| 2026-12-25 | OKC @ MIN | Total | Over 225.5 | 225.5 | 223.5 | ▼ en contra | -2.00 | — | 58 | ❌ L | -1.00 |
| 2026-12-25 | PHI @ LAL | ML | LAL ML | 57.4% | 52.7% | ▼ en contra | -4.65 | OFF_MARKET,RLM | 64 | ❌ L | -1.00 |
| 2026-12-25 | PHI @ LAL | Spread | LAL -3.5 | -3.5 | -1.5 | ▼ en contra | -2.00 | OFF_MARKET | 40 | ❌ L | -1.00 |
| 2026-12-25 | PHI @ LAL | Total | Over 223.5 | 223.5 | 218.5 | ▼ en contra | -5.00 | — | 58 | ✅ W | +0.92 |
| 2026-12-25 | MIA @ BOS | ML | MIA ML | 33.0% | 33.0% | = sin mov. | +0.03 | — | 16 | ❌ L | -1.00 |
| 2026-12-25 | MIA @ BOS | Spread | MIA +6.5 | +6.5 | +6.5 | = sin mov. | -0.00 | — | 61 | ❌ L | -1.00 |
| 2026-12-25 | MIA @ BOS | Total | Under 227.5 | 227.5 | 226.5 | ▲ a favor | +1.00 | RLM | 34 | ✅ W | +0.91 |
| 2026-12-25 | SA @ NY | ML | SA ML | 61.4% | 62.3% | ▲ a favor | +0.93 | — | 65 | ✅ W | +0.56 |
| 2026-12-25 | SA @ NY | Spread | SA -4.5 | -4.5 | -4.5 | = sin mov. | -0.00 | OFF_MARKET | 60 | ❌ L | -1.00 |
| 2026-12-25 | SA @ NY | Total | Under 214.5 | 214.5 | 211.5 | ▲ a favor | +3.00 | RLM | 35 | ✅ W | +0.91 |
| 2026-12-23 | GS @ LAC | ML | GS ML | 62.5% | 61.7% | ▼ en contra | -0.78 | — | 89 | ❌ L | -1.00 |
| 2026-12-23 | GS @ LAC | Spread | GS -4.5 | -4.5 | -4.5 | = sin mov. | -0.00 | — | 46 | ❌ L | -1.00 |
| 2026-12-23 | GS @ LAC | Total | Under 227.5 | 227.5 | 228.5 | ▼ en contra | -1.00 | — | 36 | ✅ W | +0.88 |
| 2026-12-23 | DAL @ SAC | ML | DAL ML | 70.1% | 70.1% | = sin mov. | -0.07 | — | 96 | ✅ W | +0.37 |
| 2026-12-23 | DAL @ SAC | Spread | DAL -7.5 | -7.5 | -7.5 | = sin mov. | -0.00 | — | 57 | ❌ L | -1.00 |
| 2026-12-23 | DAL @ SAC | Total | Over 227.5 | 227.5 | 226.5 | ▼ en contra | -1.00 | — | 71 | ✅ W | +0.93 |
| 2026-12-23 | DEN @ LAL | ML | DEN ML | 39.2% | 40.9% | ▲ a favor | +1.70 | GRADUAL,RLM | 11 | ✅ W | +1.45 |
| 2026-12-23 | DEN @ LAL | Spread | DEN +4.5 | +4.5 | +3.5 | ▲ a favor | +1.00 | RLM | 45 | ✅ W | +0.85 |
| 2026-12-23 | DEN @ LAL | Total | Under 232.5 | 232.5 | 232.5 | = sin mov. | -0.00 | RLM | 29 | ❌ L | -1.00 |
| 2026-12-23 | IND @ PHX | ML | IND ML | 42.7% | 45.1% | ▲ a favor | +2.37 | — | 22 | ✅ W | +1.25 |
| 2026-12-23 | IND @ PHX | Spread | IND +3.5 | +3.5 | +2.5 | ▲ a favor | +1.00 | — | 51 | ✅ W | +0.85 |
| 2026-12-23 | IND @ PHX | Total | Over 225.5 | 225.5 | 223.5 | ▼ en contra | -2.00 | RLM | 80 | ❌ L | -1.00 |
| 2026-12-23 | MIN @ MIL | ML | MIN ML | 77.7% | 79.1% | ▲ a favor | +1.42 | — | 97 | ✅ W | +0.24 |
| 2026-12-23 | MIN @ MIL | Spread | MIN -10.5 | -10.5 | -11.5 | ▲ a favor | +1.00 | OFF_MARKET | 68 | ❌ L | -1.00 |
| 2026-12-23 | MIN @ MIL | Total | Over 228.5 | 228.5 | 226.5 | ▼ en contra | -2.00 | RLM | 64 | ❌ L | -1.00 |
| 2026-12-23 | OKC @ NO | ML | OKC ML | 49.1% | 54.9% | ▲ a favor | +5.83 | — | 71 | ✅ W | +0.95 |
| 2026-12-23 | OKC @ NO | Spread | OKC +1.5 | +1.5 | -2.5 | ▲ a favor | +4.00 | OFF_MARKET | 64 | ✅ W | +0.85 |
| 2026-12-23 | OKC @ NO | Total | Over 227.5 | 227.5 | 226.5 | ▼ en contra | -1.00 | — | 66 | ❌ L | -1.00 |
| 2026-12-23 | TOR @ MEM | ML | TOR ML | 30.3% | 31.3% | ▲ a favor | +0.98 | — | 11 | ❌ L | -1.00 |
| 2026-12-23 | TOR @ MEM | Spread | TOR +6.5 | +6.5 | +6.5 | = sin mov. | -0.00 | OFF_MARKET | 47 | ❌ L | -1.00 |
| 2026-12-23 | TOR @ MEM | Total | Under 216.5 | 216.5 | 218.5 | ▼ en contra | -2.00 | — | 19 | ❌ L | -1.00 |
| 2026-12-23 | CHI @ MIA | ML | MIA ML | 74.5% | — | … pendiente | — | — | 94 | ❌ L | -1.00 |
| 2026-12-23 | CHI @ MIA | Spread | MIA -8.5 | -8.5 | -8.5 | = sin mov. | +0.00 | — | 54 | ❌ L | -1.00 |
| 2026-12-23 | CHI @ MIA | Total | Under 237.5 | 237.5 | 236.5 | ▲ a favor | +1.00 | — | 44 | ❌ L | -1.00 |
| 2026-12-23 | HOU @ PHI | ML | PHI ML | 34.2% | — | … pendiente | — | — | 20 | ❌ L | -1.00 |
| 2026-12-23 | HOU @ PHI | Spread | HOU -5.5 | -5.5 | -5.5 | = sin mov. | -0.00 | — | 57 | ✅ W | +0.88 |
| 2026-12-23 | HOU @ PHI | Total | Over 223.5 | 223.5 | 224.5 | ▲ a favor | +1.00 | RLM | 70 | ❌ L | -1.00 |
| 2026-12-23 | POR @ BOS | ML | BOS ML | 78.1% | 79.0% | ▲ a favor | +0.91 | — | 95 | ✅ W | +0.23 |
| 2026-12-23 | POR @ BOS | Spread | BOS -10.5 | -10.5 | — | … pendiente | — | — | 58 | ❌ L | -1.00 |
| 2026-12-23 | POR @ BOS | Total | Over 215.5 | 215.5 | 215.5 | = sin mov. | +0.00 | OFF_MARKET | 86 | ❌ L | -1.00 |
| 2026-12-23 | SA @ BKN | ML | BKN ML | 19.5% | — | … pendiente | — | — | 5 | ❌ L | -1.00 |
| 2026-12-23 | SA @ BKN | Spread | BKN +11.5 | +11.5 | +11.5 | = sin mov. | +0.00 | — | 43 | ✅ W | +0.91 |
| 2026-12-23 | SA @ BKN | Total | Under 215.5 | 215.5 | — | … pendiente | — | — | 14 | ✅ W | +0.90 |
| 2026-12-23 | UTAH @ NY | ML | UTAH ML | 31.4% | 32.0% | ▲ a favor | +0.63 | RLM | 6 | ✅ W | +2.06 |
| 2026-12-23 | UTAH @ NY | Spread | UTAH +6.5 | +6.5 | +6.5 | = sin mov. | -0.00 | — | 54 | ✅ W | +0.93 |
| 2026-12-23 | UTAH @ NY | Total | Over 223.5 | 223.5 | 224.5 | ▲ a favor | +1.00 | — | 68 | ✅ W | +0.87 |
| 2026-12-23 | CHA @ ORL | ML | ORL ML | 59.2% | 60.0% | ▲ a favor | +0.79 | — | 79 | ❌ L | -1.00 |
| 2026-12-23 | CHA @ ORL | Spread | ORL -3.5 | -3.5 | -3.5 | = sin mov. | +0.00 | — | 55 | ❌ L | -1.00 |
| 2026-12-23 | CHA @ ORL | Total | Over 207.5 | 207.5 | 208.5 | ▲ a favor | +1.00 | — | 82 | ✅ W | +0.88 |
| 2026-12-23 | CLE @ WSH | ML | WSH ML | 28.2% | 26.0% | ▼ en contra | -2.20 | — | 12 | ❌ L | -1.00 |
| 2026-12-23 | CLE @ WSH | Spread | WSH +7.5 | +7.5 | +8.5 | ▼ en contra | -1.00 | OFF_MARKET,RLM | 63 | ❌ L | -1.00 |
| 2026-12-23 | CLE @ WSH | Total | Over 227.5 | 227.5 | 225.5 | ▼ en contra | -2.00 | RLM | 65 | ✅ W | +0.91 |
| 2026-12-23 | DET @ ATL | ML | DET ML | 45.7% | 45.2% | = sin mov. | -0.48 | — | 34 | ❌ L | -1.00 |
| 2026-12-23 | DET @ ATL | Spread | DET +2.5 | +2.5 | +2.5 | = sin mov. | -0.00 | — | 53 | ❌ L | -1.00 |
| 2026-12-23 | DET @ ATL | Total | Over 219.5 | 219.5 | — | … pendiente | — | — | 77 | ✅ W | +0.93 |
| 2026-12-22 | DAL @ GS | ML | DAL ML | 41.7% | 58.1% | ▲ a favor | +16.37 | RLM | 46 | ✅ W | +1.30 |
| 2026-12-22 | DAL @ GS | Spread | DAL +3.5 | +3.5 | -3.5 | ▲ a favor | +7.00 | OFF_MARKET,RLM | 46 | ✅ W | +0.90 |
| 2026-12-22 | DAL @ GS | Total | Over 227.5 | 227.5 | 221.5 | ▼ en contra | -6.00 | RLM | 72 | ✅ W | +0.91 |
| 2026-12-22 | DET @ OKC | ML | DET ML | 47.3% | 52.5% | ▲ a favor | +5.25 | RLM | 28 | ✅ W | +1.03 |
| 2026-12-22 | DET @ OKC | Spread | DET +1.5 | +1.5 | -1.5 | ▲ a favor | +3.00 | OFF_MARKET,RLM | 31 | ✅ W | +0.93 |
| 2026-12-22 | DET @ OKC | Total | Over 218.5 | 218.5 | 218.5 | = sin mov. | +0.00 | — | 78 | ✅ W | +0.87 |
| 2026-12-22 | TOR @ WSH | ML | WSH ML | 51.8% | — | … pendiente | — | — | 51 | ✅ W | +0.85 |
| 2026-12-22 | TOR @ WSH | Spread | WSH -1.5 | -1.5 | — | … pendiente | — | — | 61 | ✅ W | +0.93 |
| 2026-12-22 | TOR @ WSH | Total | Under 221.5 | 221.5 | 221.5 | = sin mov. | -0.00 | — | 29 | ✅ W | +0.93 |
| 2026-12-21 | DEN @ LAC | ML | LAC ML | 26.6% | 20.7% | ▼ en contra | -5.96 | — | 6 | ❌ L | -1.00 |
| 2026-12-21 | DEN @ LAC | Spread | LAC +8.5 | +8.5 | +11.5 | ▼ en contra | -3.00 | OFF_MARKET | 47 | ❌ L | -1.00 |
| 2026-12-21 | DEN @ LAC | Total | Under 230.5 | 230.5 | 229.5 | ▲ a favor | +1.00 | — | 36 | ✅ W | +0.88 |
| 2026-12-21 | IND @ LAL | ML | IND ML | 23.4% | 22.9% | = sin mov. | -0.45 | — | 5 | ❌ L | -1.00 |
| 2026-12-21 | IND @ LAL | Spread | IND +10.5 | +10.5 | +9.5 | ▲ a favor | +1.00 | OFF_MARKET | 33 | ✅ W | +0.85 |
| 2026-12-21 | IND @ LAL | Total | Over 229.5 | 229.5 | 231.5 | ▲ a favor | +2.00 | — | 68 | ❌ L | -1.00 |
| 2026-12-21 | MEM @ NO | ML | MEM ML | 61.4% | 62.4% | ▲ a favor | +0.98 | — | 84 | ✅ W | +0.56 |
| 2026-12-21 | MEM @ NO | Spread | MEM -3.5 | -3.5 | -4.5 | ▲ a favor | +1.00 | OFF_MARKET | 57 | ✅ W | +0.88 |
| 2026-12-21 | MEM @ NO | Total | Under 227.5 | 227.5 | 228.5 | ▼ en contra | -1.00 | RLM | 33 | ✅ W | +0.94 |
| 2026-12-21 | MIL @ SA | ML | MIL ML | 13.0% | 19.4% | ▲ a favor | +6.44 | RLM | 3 | ❌ L | -1.00 |
| 2026-12-21 | MIL @ SA | Spread | SA -15.5 | -15.5 | -11.5 | ▼ en contra | -4.00 | RLM | 73 | ❌ L | -1.00 |
| 2026-12-21 | MIL @ SA | Total | Under 224.5 | 224.5 | 223.5 | ▲ a favor | +1.00 | RLM | 26 | ✅ W | +0.93 |
| 2026-12-21 | PHX @ MIN | ML | PHX ML | 25.9% | 26.5% | ▲ a favor | +0.57 | — | 10 | ✅ W | +2.71 |
| 2026-12-21 | PHX @ MIN | Spread | PHX +9.5 | +9.5 | +8.5 | ▲ a favor | +1.00 | — | 46 | ✅ W | +0.85 |
| 2026-12-21 | PHX @ MIN | Total | Over 221.5 | 221.5 | 219.5 | ▼ en contra | -2.00 | OFF_MARKET,RLM | 79 | ✅ W | +0.91 |
| 2026-12-21 | CHI @ MIA | ML | MIA ML | 72.2% | 70.9% | ▼ en contra | -1.36 | RLM | 94 | ✅ W | +0.33 |
| 2026-12-21 | CHI @ MIA | Spread | MIA -7.5 | -7.5 | -7.5 | = sin mov. | +0.00 | RLM | 69 | ❌ L | -1.00 |
| 2026-12-21 | CHI @ MIA | Total | Under 234.5 | 234.5 | 234.5 | = sin mov. | -0.00 | OFF_MARKET,RLM | 39 | ❌ L | -1.00 |
| 2026-12-21 | POR @ BKN | ML | BKN ML | 30.6% | 25.0% | ▼ en contra | -5.55 | — | 8 | ✅ W | +2.14 |
| 2026-12-21 | POR @ BKN | Spread | BKN +6.5 | +6.5 | +9.5 | ▼ en contra | -3.00 | OFF_MARKET | 45 | ✅ W | +0.93 |
| 2026-12-21 | POR @ BKN | Total | Under 221.5 | 221.5 | 221.5 | = sin mov. | -0.00 | RLM | 24 | ✅ W | +0.88 |
| 2026-12-21 | NY @ CLE | ML | CLE ML | 54.9% | 53.2% | ▼ en contra | -1.70 | RLM | 60 | ✅ W | +0.75 |
| 2026-12-21 | NY @ CLE | Spread | CLE -2.5 | -2.5 | -1.5 | ▼ en contra | -1.00 | — | 59 | ✅ W | +0.94 |
| 2026-12-21 | NY @ CLE | Total | Over 219.5 | 219.5 | — | … pendiente | — | — | 82 | ❌ L | -1.00 |
| 2026-12-21 | PHI @ CHA | ML | CHA ML | 44.0% | 47.0% | ▲ a favor | +2.94 | — | 15 | ✅ W | +1.18 |
| 2026-12-21 | PHI @ CHA | Spread | CHA +2.5 | +2.5 | +1.5 | ▲ a favor | +1.00 | RLM | 20 | ✅ W | +0.89 |
| 2026-12-21 | PHI @ CHA | Total | Over 212.5 | 212.5 | 214.5 | ▲ a favor | +2.00 | — | 88 | ❌ L | -1.00 |
| 2026-12-21 | SAC @ ORL | ML | SAC ML | 19.3% | 19.0% | = sin mov. | -0.34 | — | 8 | ❌ L | -1.00 |
| 2026-12-21 | SAC @ ORL | Spread | SAC +10.5 | +10.5 | +11.5 | ▼ en contra | -1.00 | — | 55 | ❌ L | -1.00 |
| 2026-12-21 | SAC @ ORL | Total | Under 218.5 | 218.5 | 216.5 | ▲ a favor | +2.00 | RLM | 22 | ❌ L | -1.00 |
| 2026-12-20 | IND @ LAC | ML | IND ML | 62.3% | 62.9% | ▲ a favor | +0.58 | — | 84 | ✅ W | +0.54 |
| 2026-12-20 | IND @ LAC | Spread | IND -4.5 | -4.5 | -5.5 | ▲ a favor | +1.00 | — | 61 | ✅ W | +0.91 |
| 2026-12-20 | IND @ LAC | Total | Under 224.5 | 224.5 | 225.5 | ▼ en contra | -1.00 | — | 22 | ❌ L | -1.00 |
| 2026-12-20 | DET @ BOS | ML | DET ML | 24.4% | — | … pendiente | — | — | 6 | ❌ L | -1.00 |
| 2026-12-20 | DET @ BOS | Spread | BOS -9.5 | -9.5 | — | … pendiente | — | — | 67 | ❌ L | -1.00 |
| 2026-12-20 | DET @ BOS | Total | Over 214.5 | 214.5 | — | … pendiente | — | — | 82 | ✅ W | +0.89 |
| 2026-12-20 | GS @ MIL | ML | GS ML | 59.2% | — | … pendiente | — | — | 93 | ✅ W | +0.62 |
| 2026-12-20 | GS @ MIL | Spread | GS -3.5 | -3.5 | — | … pendiente | — | — | 80 | ✅ W | +0.89 |
| 2026-12-20 | GS @ MIL | Total | Over 232.5 | 232.5 | — | … pendiente | — | — | 74 | ❌ L | -1.00 |
| 2026-12-20 | OKC @ ATL | ML | ATL ML | 48.9% | — | … pendiente | — | — | 56 | ❌ L | -1.00 |
| 2026-12-20 | OKC @ ATL | Spread | ATL +1.5 | +1.5 | — | … pendiente | — | — | 66 | ❌ L | -1.00 |
| 2026-12-20 | OKC @ ATL | Total | Over 229.5 | 229.5 | — | … pendiente | — | — | 71 | ✅ W | +0.93 |
| 2026-12-20 | SA @ NO | ML | NO ML | 21.9% | — | … pendiente | — | — | 4 | ❌ L | -1.00 |
| 2026-12-20 | SA @ NO | Spread | NO +10.5 | +10.5 | — | … pendiente | — | — | 46 | ❌ L | -1.00 |
| 2026-12-20 | SA @ NO | Total | Under 225.5 | 225.5 | — | … pendiente | — | — | 28 | ✅ W | +0.91 |
| 2026-12-20 | SAC @ MIA | ML | SAC ML | 16.6% | 14.8% | ▼ en contra | -1.79 | — | 3 | ❌ L | -1.00 |
| 2026-12-20 | SAC @ MIA | Spread | SAC +13.5 | +13.5 | +14.5 | ▼ en contra | -1.00 | RLM | 40 | ✅ W | +0.91 |
| 2026-12-20 | SAC @ MIA | Total | Under 233.5 | 233.5 | 233.5 | = sin mov. | -0.00 | RLM | 27 | ✅ W | +0.91 |
| 2026-12-20 | UTAH @ CLE | ML | UTAH ML | 26.2% | 27.4% | ▲ a favor | +1.27 | RLM | 6 | ❌ L | -1.00 |
| 2026-12-20 | UTAH @ CLE | Spread | UTAH +8.5 | +8.5 | +8.5 | = sin mov. | -0.00 | OFF_MARKET,RLM | 37 | ✅ W | +0.93 |
| 2026-12-20 | UTAH @ CLE | Total | Over 237.5 | 237.5 | 237.5 | = sin mov. | +0.00 | RLM | 63 | ❌ L | -1.00 |
| 2026-12-20 | PHX @ MEM | ML | MEM ML | 61.9% | 63.1% | ▲ a favor | +1.17 | GRADUAL | 79 | ❌ L | -1.00 |
| 2026-12-20 | PHX @ MEM | Spread | MEM -4.5 | -4.5 | -5.5 | ▲ a favor | +1.00 | GRADUAL,OFF_MARKET | 63 | ❌ L | -1.00 |
| 2026-12-20 | PHX @ MEM | Total | Over 222.5 | 222.5 | 220.5 | ▼ en contra | -2.00 | RLM | 85 | ❌ L | -1.00 |
| 2026-12-20 | HOU @ TOR | ML | HOU ML | 72.5% | 72.2% | = sin mov. | -0.24 | RLM | 93 | ❌ L | -1.00 |
| 2026-12-20 | HOU @ TOR | Spread | HOU -7.5 | -7.5 | -8.5 | ▲ a favor | +1.00 | — | 73 | ❌ L | -1.00 |
| 2026-12-20 | HOU @ TOR | Total | Over 221.5 | 221.5 | 223.5 | ▲ a favor | +2.00 | — | 82 | ❌ L | -1.00 |
| 2026-12-18 | CHI @ SA | ML | CHI ML | 17.7% | 17.7% | = sin mov. | -0.03 | RLM | 5 | ✅ W | +4.43 |
| 2026-12-18 | CHI @ SA | Spread | CHI +12.5 | +12.5 | +12.5 | = sin mov. | -0.00 | OFF_MARKET | 44 | ✅ W | +0.95 |
| 2026-12-18 | CHI @ SA | Total | Over 223.5 | 223.5 | 224.5 | ▲ a favor | +1.00 | RLM | 85 | ❌ L | -1.00 |
| 2026-12-18 | HOU @ MEM | ML | MEM ML | 41.9% | 34.7% | ▼ en contra | -7.27 | — | 14 | ❌ L | -1.00 |
| 2026-12-18 | HOU @ MEM | Spread | MEM +3.5 | +3.5 | +5.5 | ▼ en contra | -2.00 | GRADUAL,RLM | 41 | ❌ L | -1.00 |
| 2026-12-18 | HOU @ MEM | Total | Over 222.5 | 222.5 | 222.5 | = sin mov. | +0.00 | — | 88 | ✅ W | +0.93 |
| 2026-12-18 | LAL @ MIN | ML | MIN ML | 50.2% | 54.3% | ▲ a favor | +4.05 | RLM | 43 | ❌ L | -1.00 |
| 2026-12-18 | LAL @ MIN | Spread | MIN -1.5 | -1.5 | -2.5 | ▲ a favor | +1.00 | OFF_MARKET,RLM | 34 | ❌ L | -1.00 |
| 2026-12-18 | LAL @ MIN | Total | Over 225.5 | 225.5 | 225.5 | = sin mov. | +0.00 | — | 91 | ✅ W | +0.89 |
| 2026-12-18 | PHX @ MIL | ML | MIL ML | 32.4% | — | … pendiente | — | — | 6 | ❌ L | -1.00 |
| 2026-12-18 | PHX @ MIL | Spread | MIL +7.5 | +7.5 | +6.5 | ▲ a favor | +1.00 | — | 26 | ✅ W | +0.85 |
| 2026-12-18 | PHX @ MIL | Total | Over 227.5 | 227.5 | 226.5 | ▼ en contra | -1.00 | GRADUAL,RLM | 82 | ✅ W | +0.94 |
| 2026-12-18 | SAC @ NO | ML | NO ML | 72.5% | — | … pendiente | — | RLM | 94 | ❌ L | -1.00 |
| 2026-12-18 | SAC @ NO | Spread | NO -8.5 | -8.5 | — | … pendiente | — | OFF_MARKET | 60 | ❌ L | -1.00 |
| 2026-12-18 | SAC @ NO | Total | Under 232.5 | 232.5 | 231.5 | ▲ a favor | +1.00 | — | 31 | ❌ L | -1.00 |
| 2026-12-18 | CLE @ DET | ML | DET ML | 50.3% | — | … pendiente | — | — | 45 | ✅ W | +0.91 |
| 2026-12-18 | CLE @ DET | Spread | CLE +1.5 | +1.5 | — | … pendiente | — | OFF_MARKET | 64 | ❌ L | -1.00 |
| 2026-12-18 | CLE @ DET | Total | Over 222.5 | 222.5 | — | … pendiente | — | — | 83 | ✅ W | +0.91 |
| 2026-12-18 | ORL @ BKN | ML | ORL ML | 56.5% | 58.3% | ▲ a favor | +1.77 | — | 83 | ✅ W | +0.70 |
| 2026-12-18 | ORL @ BKN | Spread | ORL -2.5 | -2.5 | -3.5 | ▲ a favor | +1.00 | OFF_MARKET | 62 | ✅ W | +0.89 |
| 2026-12-18 | ORL @ BKN | Total | Over 215.5 | 215.5 | 214.5 | ▼ en contra | -1.00 | OFF_MARKET,RLM | 88 | ❌ L | -1.00 |
| 2026-12-18 | UTAH @ BOS | ML | UTAH ML | 17.5% | 18.0% | = sin mov. | +0.47 | — | 3 | ❌ L | -1.00 |
| 2026-12-18 | UTAH @ BOS | Spread | BOS -12.5 | -12.5 | -12.5 | = sin mov. | +0.00 | OFF_MARKET | 71 | ✅ W | +0.89 |
| 2026-12-18 | UTAH @ BOS | Total | Under 222.5 | 222.5 | 225.5 | ▼ en contra | -3.00 | — | 14 | ❌ L | -1.00 |
| 2026-12-18 | GS @ TOR | ML | GS ML | 49.2% | 58.3% | ▲ a favor | +9.07 | — | 77 | ❌ L | -1.00 |
| 2026-12-18 | GS @ TOR | Spread | GS +1.5 | +1.5 | -3.5 | ▲ a favor | +5.00 | OFF_MARKET | 67 | ❌ L | -1.00 |
| 2026-12-18 | GS @ TOR | Total | Over 223.5 | 223.5 | 227.5 | ▲ a favor | +4.00 | — | 86 | ✅ W | +0.91 |
| 2026-12-18 | LAC @ MIA | ML | LAC ML | 19.4% | 22.9% | ▲ a favor | +3.48 | RLM | 3 | ❌ L | -1.00 |
| 2026-12-18 | LAC @ MIA | Spread | MIA -11.5 | -11.5 | -10.5 | ▼ en contra | -1.00 | OFF_MARKET | 80 | ❌ L | -1.00 |
| 2026-12-18 | LAC @ MIA | Total | Under 230.5 | 230.5 | 230.5 | = sin mov. | -0.00 | GRADUAL | 23 | ✅ W | +0.88 |
| 2026-12-18 | NY @ WSH | ML | WSH ML | 31.0% | 24.9% | ▼ en contra | -6.10 | — | 10 | ✅ W | +2.10 |
| 2026-12-18 | NY @ WSH | Spread | WSH +7.5 | +7.5 | +9.5 | ▼ en contra | -2.00 | OFF_MARKET | 50 | ✅ W | +0.85 |
| 2026-12-18 | NY @ WSH | Total | Over 219.5 | 219.5 | 220.5 | ▲ a favor | +1.00 | — | 87 | ❌ L | -1.00 |
| 2026-12-18 | OKC @ CHA | ML | CHA ML | 41.4% | 40.1% | ▼ en contra | -1.23 | — | 10 | ✅ W | +1.32 |
| 2026-12-18 | OKC @ CHA | Spread | CHA +3.5 | +3.5 | +3.5 | = sin mov. | +0.00 | OFF_MARKET,RLM | 25 | ✅ W | +0.92 |
| 2026-12-18 | OKC @ CHA | Total | Over 213.5 | 213.5 | 210.5 | ▼ en contra | -3.00 | OFF_MARKET,RLM | 88 | ✅ W | +0.94 |
| 2026-12-17 | ATL @ DEN | ML | ATL ML | 38.5% | 39.2% | ▲ a favor | +0.68 | RLM | 15 | ✅ W | +1.49 |
| 2026-12-17 | ATL @ DEN | Spread | ATL +4.5 | +4.5 | +3.5 | ▲ a favor | +1.00 | OFF_MARKET | 34 | ✅ W | +0.89 |
| 2026-12-17 | ATL @ DEN | Total | Under 233.5 | 233.5 | 234.5 | ▼ en contra | -1.00 | OFF_MARKET | 38 | ❌ L | -1.00 |
| 2026-12-17 | DAL @ PHI | ML | DAL ML | 28.0% | 26.2% | ▼ en contra | -1.77 | — | 15 | ❌ L | -1.00 |
| 2026-12-17 | DAL @ PHI | Spread | DAL +7.5 | +7.5 | +7.5 | = sin mov. | -0.00 | OFF_MARKET | 53 | ✅ W | +0.96 |
| 2026-12-17 | DAL @ PHI | Total | Over 225.5 | 225.5 | 223.5 | ▼ en contra | -2.00 | — | 80 | ❌ L | -1.00 |
| 2026-12-17 | POR @ IND | ML | IND ML | 45.9% | 46.8% | ▲ a favor | +0.91 | — | 45 | ❌ L | -1.00 |
| 2026-12-17 | POR @ IND | Spread | IND +2.5 | +2.5 | +1.5 | ▲ a favor | +1.00 | OFF_MARKET | 48 | ❌ L | -1.00 |
| 2026-12-17 | POR @ IND | Total | Under 227.5 | 227.5 | 227.5 | = sin mov. | -0.00 | — | 21 | ✅ W | +0.94 |
| 2026-12-16 | LAL @ MIN | ML | MIN ML | 57.1% | 49.6% | ▼ en contra | -7.58 | — | 58 | ❌ L | -1.00 |
| 2026-12-16 | LAL @ MIN | Spread | MIN -2.5 | -2.5 | +1.5 | ▼ en contra | -4.00 | OFF_MARKET | 45 | ❌ L | -1.00 |
| 2026-12-16 | LAL @ MIN | Total | Under 225.5 | 225.5 | 225.5 | = sin mov. | -0.00 | OFF_MARKET | 13 | ❌ L | -1.00 |
| 2026-12-16 | MIL @ HOU | ML | MIL ML | 13.3% | 12.2% | ▼ en contra | -1.18 | — | 4 | ❌ L | -1.00 |
| 2026-12-16 | MIL @ HOU | Spread | HOU -14.5 | -14.5 | -16.5 | ▲ a favor | +2.00 | OFF_MARKET | 60 | ❌ L | -1.00 |
| 2026-12-16 | MIL @ HOU | Total | Over 228.5 | 228.5 | 231.5 | ▲ a favor | +3.00 | RLM | 78 | ✅ W | +0.91 |
| 2026-12-16 | MIA @ MEM | ML | MEM ML | 45.1% | 46.3% | ▲ a favor | +1.29 | — | 14 | ✅ W | +1.13 |
| 2026-12-16 | MIA @ MEM | Spread | MEM +1.5 | +1.5 | +1.5 | = sin mov. | +0.00 | OFF_MARKET,RLM | 25 | ✅ W | +0.88 |
| 2026-12-16 | MIA @ MEM | Total | Over 229.5 | 229.5 | 228.5 | ▼ en contra | -1.00 | RLM | 90 | ❌ L | -1.00 |
| 2026-12-16 | NY @ NO | ML | NO ML | 32.1% | 31.1% | ▼ en contra | -1.01 | — | 6 | ❌ L | -1.00 |
| 2026-12-16 | NY @ NO | Spread | NO +6.5 | +6.5 | +6.5 | = sin mov. | +0.00 | — | 41 | ✅ W | +0.85 |
| 2026-12-16 | NY @ NO | Total | Under 223.5 | 223.5 | 226.5 | ▼ en contra | -3.00 | — | 17 | ❌ L | -1.00 |
| 2026-12-16 | SAC @ OKC | ML | OKC ML | 84.7% | 85.3% | ▲ a favor | +0.62 | RLM | 96 | ✅ W | +0.14 |
| 2026-12-16 | SAC @ OKC | Spread | OKC -14.5 | -14.5 | -15.5 | ▲ a favor | +1.00 | — | 55 | ❌ L | -1.00 |
| 2026-12-16 | SAC @ OKC | Total | Under 226.5 | 226.5 | 224.5 | ▲ a favor | +2.00 | — | 17 | ✅ W | +0.93 |
| 2026-12-16 | UTAH @ CHI | ML | CHI ML | 53.2% | 50.0% | ▼ en contra | -3.16 | OFF_MARKET,RLM | 72 | ✅ W | +0.81 |
| 2026-12-16 | UTAH @ CHI | Spread | CHI -1.5 | -1.5 | +1.5 | ▼ en contra | -3.00 | OFF_MARKET,RLM | 62 | ✅ W | +0.88 |
| 2026-12-16 | UTAH @ CHI | Total | Under 235.5 | 235.5 | 236.5 | ▼ en contra | -1.00 | — | 30 | ✅ W | +0.93 |
| 2026-12-16 | DAL @ BKN | ML | DAL ML | 59.3% | 62.2% | ▲ a favor | +2.92 | — | 77 | ✅ W | +0.62 |
| 2026-12-16 | DAL @ BKN | Spread | DAL -3.5 | -3.5 | -4.5 | ▲ a favor | +1.00 | OFF_MARKET | 78 | ✅ W | +0.94 |
| 2026-12-16 | DAL @ BKN | Total | Over 225.5 | 225.5 | — | … pendiente | — | — | 81 | ✅ W | +0.91 |
| 2026-12-16 | SA @ TOR | ML | TOR ML | 47.9% | 59.1% | ▲ a favor | +11.20 | RLM | 14 | ❌ L | -1.00 |
| 2026-12-16 | SA @ TOR | Spread | TOR +1.5 | +1.5 | -3.5 | ▲ a favor | +5.00 | RLM | 19 | ❌ L | -1.00 |
| 2026-12-16 | SA @ TOR | Total | Over 218.5 | 218.5 | 217.5 | ▼ en contra | -1.00 | RLM | 92 | ❌ L | -1.00 |
| 2026-12-16 | CLE @ ORL | ML | ORL ML | 59.2% | 56.3% | ▼ en contra | -2.83 | RLM | 66 | ❌ L | -1.00 |
| 2026-12-16 | CLE @ ORL | Spread | ORL -3.5 | -3.5 | -2.5 | ▼ en contra | -1.00 | — | 48 | ❌ L | -1.00 |
| 2026-12-16 | CLE @ ORL | Total | Over 217.5 | 217.5 | 219.5 | ▲ a favor | +2.00 | — | 92 | ✅ W | +0.95 |
| 2026-12-16 | GS @ IND | ML | IND ML | 52.5% | 61.5% | ▲ a favor | +8.94 | — | 51 | ✅ W | +0.83 |
| 2026-12-16 | GS @ IND | Spread | IND -1.5 | -1.5 | -4.5 | ▲ a favor | +3.00 | OFF_MARKET | 49 | ✅ W | +0.94 |
| 2026-12-16 | GS @ IND | Total | Over 232.5 | 232.5 | 228.5 | ▼ en contra | -4.00 | RLM | 80 | ✅ W | +0.89 |
| 2026-12-16 | LAC @ CHA | ML | LAC ML | 41.8% | 40.9% | ▼ en contra | -0.88 | — | 27 | ❌ L | -1.00 |
| 2026-12-16 | LAC @ CHA | Spread | LAC +3.5 | +3.5 | +3.5 | = sin mov. | -0.00 | — | 48 | ❌ L | -1.00 |
| 2026-12-16 | LAC @ CHA | Total | Over 213.5 | 213.5 | 211.5 | ▼ en contra | -2.00 | RLM | 91 | ❌ L | -1.00 |
| 2026-12-16 | PHX @ DET | ML | DET ML | 63.5% | 64.2% | ▲ a favor | +0.71 | — | 82 | ❌ L | -1.00 |
| 2026-12-16 | PHX @ DET | Spread | DET -4.5 | -4.5 | -5.5 | ▲ a favor | +1.00 | — | 56 | ❌ L | -1.00 |
| 2026-12-16 | PHX @ DET | Total | Over 216.5 | 216.5 | 215.5 | ▼ en contra | -1.00 | — | 87 | ✅ W | +0.95 |
| 2026-12-16 | WSH @ BOS | ML | BOS ML | 82.5% | 81.1% | ▼ en contra | -1.33 | — | 94 | ✅ W | +0.16 |
| 2026-12-16 | WSH @ BOS | Spread | BOS -11.5 | -11.5 | -11.5 | = sin mov. | +0.00 | RLM | 66 | ❌ L | -1.00 |
| 2026-12-16 | WSH @ BOS | Total | Over 218.5 | 218.5 | 217.5 | ▼ en contra | -1.00 | — | 89 | ✅ W | +0.91 |
| 2026-12-15 | DEN @ POR | ML | DEN ML | 54.1% | — | … pendiente | — | — | 65 | ✅ W | +0.78 |
| 2026-12-15 | DEN @ POR | Spread | DEN -2.5 | -2.5 | — | … pendiente | — | — | 69 | ✅ W | +0.96 |
| 2026-12-15 | DEN @ POR | Total | Over 233.5 | 233.5 | — | … pendiente | — | — | 74 | ❌ L | -1.00 |
| 2026-12-15 | SA @ CLE | ML | SA ML | 63.4% | — | … pendiente | — | — | 85 | ✅ W | +0.52 |
| 2026-12-15 | SA @ CLE | Spread | SA -4.5 | -4.5 | — | … pendiente | — | — | 75 | ❌ L | -1.00 |
| 2026-12-15 | SA @ CLE | Total | Under 224.5 | 224.5 | — | … pendiente | — | — | 12 | ❌ L | -1.00 |
| 2026-12-14 | NO @ LAL | ML | NO ML | 31.2% | 28.7% | ▼ en contra | -2.43 | — | 10 | ❌ L | -1.00 |
| 2026-12-14 | NO @ LAL | Spread | NO +6.5 | +6.5 | +7.5 | ▼ en contra | -1.00 | — | 56 | ❌ L | -1.00 |
| 2026-12-14 | NO @ LAL | Total | Under 228.5 | 228.5 | 225.5 | ▲ a favor | +3.00 | RLM | 22 | ✅ W | +0.91 |
| 2026-12-14 | ATL @ PHX | ML | ATL ML | 43.7% | 47.7% | ▲ a favor | +4.05 | — | 53 | ❌ L | -1.00 |
| 2026-12-14 | ATL @ PHX | Spread | ATL +2.5 | +2.5 | +1.5 | ▲ a favor | +1.00 | — | 64 | ❌ L | -1.00 |
| 2026-12-14 | ATL @ PHX | Total | Over 222.5 | 222.5 | 222.5 | = sin mov. | +0.00 | — | 81 | ✅ W | +0.88 |
| 2026-12-14 | MIN @ UTAH | ML | MIN ML | 65.7% | 64.2% | ▼ en contra | -1.52 | RLM | 89 | ✅ W | +0.46 |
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
| 2026-12-14 | MIA @ CHI | Total | Under 234.5 | 234.5 | 233.5 | ▲ a favor | +1.00 | OFF_MARKET,RLM | 34 | ❌ L | -1.00 |
| 2026-12-14 | MIL @ DAL | ML | DAL ML | 71.0% | 71.7% | ▲ a favor | +0.69 | — | 93 | ✅ W | +0.35 |
| 2026-12-14 | MIL @ DAL | Spread | DAL -7.5 | -7.5 | -7.5 | = sin mov. | +0.00 | — | 73 | ✅ W | +0.88 |
| 2026-12-14 | MIL @ DAL | Total | Over 231.5 | 231.5 | 232.5 | ▲ a favor | +1.00 | — | 61 | ❌ L | -1.00 |
| 2026-12-14 | WSH @ BOS | ML | BOS ML | 78.7% | 72.5% | ▼ en contra | -6.17 | RLM | 91 | ✅ W | +0.22 |
| 2026-12-14 | WSH @ BOS | Spread | BOS -10.5 | -10.5 | -8.5 | ▼ en contra | -2.00 | — | 44 | ✅ W | +0.85 |
| 2026-12-14 | WSH @ BOS | Total | Over 213.5 | 213.5 | 212.5 | ▼ en contra | -1.00 | — | 84 | ✅ W | +0.93 |
| 2026-12-14 | BKN @ DET | ML | BKN ML | 26.5% | 25.0% | ▼ en contra | -1.58 | — | 9 | ✅ W | +2.62 |
| 2026-12-14 | BKN @ DET | Spread | DET -8.5 | -8.5 | -9.5 | ▲ a favor | +1.00 | OFF_MARKET | 50 | ❌ L | -1.00 |
| 2026-12-14 | BKN @ DET | Total | Over 212.5 | 212.5 | 213.5 | ▲ a favor | +1.00 | — | 81 | ✅ W | +0.89 |
| 2026-12-14 | PHI @ ORL | ML | ORL ML | 44.9% | 46.8% | ▲ a favor | +1.90 | RLM | 24 | ✅ W | +1.14 |
| 2026-12-14 | PHI @ ORL | Spread | ORL +2.5 | +2.5 | +1.5 | ▲ a favor | +1.00 | RLM | 27 | ✅ W | +0.88 |
| 2026-12-14 | PHI @ ORL | Total | Over 210.5 | 210.5 | 210.5 | = sin mov. | +0.00 | — | 81 | ✅ W | +0.91 |
| 2026-12-14 | TOR @ CHA | ML | TOR ML | 52.5% | 50.2% | ▼ en contra | -2.30 | — | 73 | ❌ L | -1.00 |
| 2026-12-14 | TOR @ CHA | Spread | TOR -1.5 | -1.5 | -1.5 | = sin mov. | -0.00 | — | 75 | ❌ L | -1.00 |
| 2026-12-14 | TOR @ CHA | Total | Over 210.5 | 210.5 | 211.5 | ▲ a favor | +1.00 | — | 81 | ❌ L | -1.00 |
| 2026-12-13 | NO @ SAC | ML | NO ML | 61.6% | — | … pendiente | — | — | 76 | ✅ W | +0.56 |
| 2026-12-13 | NO @ SAC | Spread | NO -4.5 | -4.5 | — | … pendiente | — | — | 76 | ✅ W | +0.91 |
| 2026-12-13 | NO @ SAC | Total | Under 231.5 | 231.5 | — | … pendiente | — | — | 56 | ❌ L | -1.00 |
| 2026-12-13 | LAC @ SA | ML | LAC ML | 29.3% | — | … pendiente | — | — | 6 | ❌ L | -1.00 |
| 2026-12-13 | LAC @ SA | Spread | LAC +7.5 | +7.5 | — | … pendiente | — | — | 23 | ✅ W | +0.89 |
| 2026-12-13 | LAC @ SA | Total | Under 220.5 | 220.5 | — | … pendiente | — | — | 23 | ✅ W | +0.91 |
| 2026-12-13 | HOU @ CHI | ML | HOU ML | 78.3% | — | … pendiente | — | — | 91 | ❌ L | -1.00 |
| 2026-12-13 | HOU @ CHI | Spread | HOU -10.5 | -10.5 | — | … pendiente | — | — | 50 | ❌ L | -1.00 |
| 2026-12-13 | HOU @ CHI | Total | Over 226.5 | 226.5 | — | … pendiente | — | — | 81 | ❌ L | -1.00 |
| 2026-12-13 | DET @ IND | ML | IND ML | 52.6% | — | … pendiente | — | — | 53 | ✅ W | +0.83 |
| 2026-12-13 | DET @ IND | Spread | IND -1.5 | -1.5 | — | … pendiente | — | — | 68 | ✅ W | +0.91 |
| 2026-12-13 | DET @ IND | Total | Over 218.5 | 218.5 | — | … pendiente | — | — | 85 | ✅ W | +0.93 |
| 2026-12-13 | TOR @ OKC | ML | TOR ML | 36.3% | — | … pendiente | — | — | 25 | ❌ L | -1.00 |
| 2026-12-13 | TOR @ OKC | Spread | TOR +5.5 | +5.5 | — | … pendiente | — | — | 43 | ❌ L | -1.00 |
| 2026-12-13 | TOR @ OKC | Total | Over 222.5 | 222.5 | — | … pendiente | — | — | 81 | ✅ W | +0.89 |
| 2026-12-13 | BOS @ BKN | ML | BKN ML | 26.6% | — | … pendiente | — | — | 7 | ❌ L | -1.00 |
| 2026-12-13 | BOS @ BKN | Spread | BKN +8.5 | +8.5 | — | … pendiente | — | — | 38 | ❌ L | -1.00 |
| 2026-12-13 | BOS @ BKN | Total | Over 212.5 | 212.5 | — | … pendiente | — | — | 82 | ✅ W | +0.91 |
| 2026-12-12 | ATL @ POR | ML | ATL ML | 48.2% | — | … pendiente | — | RLM | 37 | ✅ W | +0.99 |
| 2026-12-12 | ATL @ POR | Spread | ATL +1.5 | +1.5 | +1.5 | = sin mov. | -0.00 | RLM | 36 | ✅ W | +0.87 |
| 2026-12-12 | ATL @ POR | Total | Under 228.5 | 228.5 | 228.5 | = sin mov. | -0.00 | OFF_MARKET | 31 | ❌ L | -1.00 |
| 2026-12-12 | DEN @ UTAH | ML | UTAH ML | 34.3% | 33.1% | ▼ en contra | -1.16 | — | 12 | ❌ L | -1.00 |
| 2026-12-12 | DEN @ UTAH | Spread | UTAH +5.5 | +5.5 | +5.5 | = sin mov. | +0.00 | RLM | 39 | ❌ L | -1.00 |
| 2026-12-12 | DEN @ UTAH | Total | Under 236.5 | 236.5 | 236.5 | = sin mov. | -0.00 | — | 43 | ❌ L | -1.00 |
| 2026-12-12 | MIN @ PHX | ML | MIN ML | 54.3% | 51.5% | ▼ en contra | -2.73 | RLM | 70 | ✅ W | +0.77 |
| 2026-12-12 | MIN @ PHX | Spread | MIN -2.5 | -2.5 | -1.5 | ▼ en contra | -1.00 | OFF_MARKET,RLM | 63 | ✅ W | +0.95 |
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
| 2026-12-11 | SA @ BOS | ML | BOS ML | 41.7% | 44.9% | ▲ a favor | +3.16 | RLM | 34 | ✅ W | +1.30 |
| 2026-12-11 | SA @ BOS | Spread | BOS +2.5 | +2.5 | +2.5 | = sin mov. | +0.00 | RLM | 40 | ✅ W | +0.95 |
| 2026-12-11 | SA @ BOS | Total | Over 211.5 | 211.5 | 213.5 | ▲ a favor | +2.00 | — | 81 | ❌ L | -1.00 |
| 2026-12-10 | HOU @ LAC | ML | LAC ML | 24.0% | 22.9% | ▼ en contra | -1.09 | — | 4 | ❌ L | -1.00 |
| 2026-12-10 | HOU @ LAC | Spread | HOU -9.5 | -9.5 | -9.5 | = sin mov. | -0.00 | OFF_MARKET,RLM | 75 | ✅ W | +0.91 |
| 2026-12-10 | HOU @ LAC | Total | Over 221.5 | 221.5 | 220.5 | ▼ en contra | -1.00 | — | 78 | ✅ W | +0.88 |
| 2026-12-10 | DEN @ GS | ML | DEN ML | 51.3% | 54.3% | ▲ a favor | +2.96 | — | 45 | ❌ L | -1.00 |
| 2026-12-10 | DEN @ GS | Spread | DEN -1.5 | -1.5 | -2.5 | ▲ a favor | +1.00 | OFF_MARKET | 38 | ❌ L | -1.00 |
| 2026-12-10 | DEN @ GS | Total | Under 231.5 | 231.5 | 233.5 | ▼ en contra | -2.00 | — | 39 | ❌ L | -1.00 |
| 2026-12-10 | MIN @ SAC | ML | MIN ML | 77.7% | 78.3% | ▲ a favor | +0.59 | — | 96 | ❌ L | -1.00 |
| 2026-12-10 | MIN @ SAC | Spread | MIN -9.5 | -9.5 | -10.5 | ▲ a favor | +1.00 | — | 68 | ❌ L | -1.00 |
| 2026-12-10 | MIN @ SAC | Total | Under 217.5 | 217.5 | 216.5 | ▲ a favor | +1.00 | — | 21 | ✅ W | +0.87 |
| 2026-12-10 | UTAH @ LAL | ML | UTAH ML | 32.2% | 34.3% | ▲ a favor | +2.04 | — | 8 | ✅ W | +1.98 |
| 2026-12-10 | UTAH @ LAL | Spread | UTAH +6.5 | +6.5 | +5.5 | ▲ a favor | +1.00 | OFF_MARKET | 44 | ✅ W | +0.91 |
| 2026-12-10 | UTAH @ LAL | Total | Under 222.5 | 222.5 | 224.5 | ▼ en contra | -2.00 | — | 27 | ❌ L | -1.00 |
| 2026-12-10 | OKC @ PHX | ML | OKC ML | 56.8% | 60.0% | ▲ a favor | +3.18 | — | 82 | ✅ W | +0.69 |
| 2026-12-10 | OKC @ PHX | Spread | OKC -2.5 | -2.5 | -3.5 | ▲ a favor | +1.00 | OFF_MARKET | 65 | ✅ W | +0.87 |
| 2026-12-10 | OKC @ PHX | Total | Over 221.5 | 221.5 | 222.5 | ▲ a favor | +1.00 | RLM | 77 | ✅ W | +0.88 |
| 2026-12-10 | POR @ DAL | ML | POR ML | 47.8% | — | … pendiente | — | — | 45 | ❌ L | -1.00 |
| 2026-12-10 | POR @ DAL | Spread | POR +1.5 | +1.5 | — | … pendiente | — | — | 49 | ❌ L | -1.00 |
| 2026-12-10 | POR @ DAL | Total | Under 226.5 | 226.5 | — | … pendiente | — | — | 27 | ✅ W | +0.88 |
| 2026-12-10 | TOR @ MIL | ML | MIL ML | 30.3% | 29.4% | ▼ en contra | -0.92 | OFF_MARKET | 9 | ❌ L | -1.00 |
| 2026-12-10 | TOR @ MIL | Spread | MIL +6.5 | +6.5 | +6.5 | = sin mov. | +0.00 | OFF_MARKET,RLM | 33 | ❌ L | -1.00 |
| 2026-12-10 | TOR @ MIL | Total | Over 224.5 | 224.5 | 226.5 | ▲ a favor | +2.00 | — | 65 | ✅ W | +0.91 |
| 2026-12-10 | CLE @ MIA | ML | MIA ML | 53.4% | — | … pendiente | — | — | 79 | ✅ W | +0.80 |
| 2026-12-10 | CLE @ MIA | Spread | MIA -1.5 | -1.5 | — | … pendiente | — | — | 76 | ✅ W | +0.88 |
| 2026-12-10 | CLE @ MIA | Total | Over 235.5 | 235.5 | — | … pendiente | — | — | 67 | ❌ L | -1.00 |
| 2026-12-10 | NO @ BKN | ML | BKN ML | 51.5% | — | … pendiente | — | — | 51 | ✅ W | +0.86 |
| 2026-12-10 | NO @ BKN | Spread | BKN -1.5 | -1.5 | — | … pendiente | — | OFF_MARKET | 65 | ✅ W | +0.95 |
| 2026-12-10 | NO @ BKN | Total | Over 231.5 | 231.5 | 231.5 | = sin mov. | +0.00 | — | 53 | ✅ W | +0.94 |
| 2026-12-10 | CHI @ ORL | ML | CHI ML | 25.2% | 25.6% | = sin mov. | +0.34 | — | 12 | ✅ W | +2.81 |
| 2026-12-10 | CHI @ ORL | Spread | ORL -8.5 | -8.5 | -7.5 | ▼ en contra | -1.00 | OFF_MARKET | 48 | ❌ L | -1.00 |
| 2026-12-10 | CHI @ ORL | Total | Under 221.5 | 221.5 | 220.5 | ▲ a favor | +1.00 | RLM | 39 | ✅ W | +0.91 |
| 2026-12-10 | DET @ PHI | ML | DET ML | 35.4% | — | … pendiente | — | — | 9 | ✅ W | +1.71 |
| 2026-12-10 | DET @ PHI | Spread | DET +5.5 | +5.5 | — | … pendiente | — | — | 28 | ✅ W | +0.89 |
| 2026-12-10 | DET @ PHI | Total | Under 213.5 | 213.5 | — | … pendiente | — | — | 17 | ✅ W | +0.94 |
| 2026-12-10 | IND @ WSH | ML | IND ML | 62.5% | 63.7% | ▲ a favor | +1.13 | — | 88 | ❌ L | -1.00 |
| 2026-12-10 | IND @ WSH | Spread | IND -4.5 | -4.5 | -5.5 | ▲ a favor | +1.00 | OFF_MARKET | 79 | ❌ L | -1.00 |
| 2026-12-10 | IND @ WSH | Total | Over 232.5 | 232.5 | 232.5 | = sin mov. | +0.00 | — | 62 | ❌ L | -1.00 |
| 2026-12-10 | NY @ CHA | ML | CHA ML | 34.3% | 36.3% | ▲ a favor | +1.98 | RLM | 7 | ❌ L | -1.00 |
| 2026-12-10 | NY @ CHA | Spread | CHA +5.5 | +5.5 | +4.5 | ▲ a favor | +1.00 | — | 15 | ❌ L | -1.00 |
| 2026-12-10 | NY @ CHA | Total | Over 207.5 | 207.5 | 208.5 | ▲ a favor | +1.00 | — | 88 | ✅ W | +0.92 |
| 2026-12-08 | SA @ MEM | ML | SA ML | 72.6% | 76.7% | ▲ a favor | +4.05 | — | 91 | ✅ W | +0.32 |
| 2026-12-08 | SA @ MEM | Spread | SA -7.5 | -7.5 | -9.5 | ▲ a favor | +2.00 | OFF_MARKET | 58 | ✅ W | +0.87 |
| 2026-12-08 | SA @ MEM | Total | Over 221.5 | 221.5 | 217.5 | ▼ en contra | -4.00 | RLM | 84 | ❌ L | -1.00 |
| 2026-12-08 | BOS @ ATL | ML | ATL ML | 40.1% | 36.3% | ▼ en contra | -3.87 | — | 23 | ❌ L | -1.00 |
| 2026-12-08 | BOS @ ATL | Spread | BOS -3.5 | -3.5 | -5.5 | ▲ a favor | +2.00 | OFF_MARKET | 50 | ✅ W | +0.87 |
| 2026-12-08 | BOS @ ATL | Total | Under 215.5 | 215.5 | 217.5 | ▼ en contra | -2.00 | — | 28 | ✅ W | +0.91 |
| 2026-12-07 | BKN @ CHI | ML | CHI ML | 58.4% | 57.3% | ▼ en contra | -1.09 | — | 84 | ❌ L | -1.00 |
| 2026-12-07 | BKN @ CHI | Spread | CHI -3.5 | -3.5 | -3.5 | = sin mov. | +0.00 | OFF_MARKET,RLM | 75 | ❌ L | -1.00 |
| 2026-12-07 | BKN @ CHI | Total | Over 230.5 | 230.5 | 229.5 | ▼ en contra | -1.00 | RLM | 73 | ❌ L | -1.00 |
| 2026-12-07 | GS @ NO | ML | NO ML | 42.8% | 41.7% | ▼ en contra | -1.09 | — | 21 | ❌ L | -1.00 |
| 2026-12-07 | GS @ NO | Spread | NO +3.5 | +3.5 | +3.5 | = sin mov. | +0.00 | — | 39 | ✅ W | +0.87 |
| 2026-12-07 | GS @ NO | Total | Under 230.5 | 230.5 | 235.5 | ▼ en contra | -5.00 | — | 41 | ❌ L | -1.00 |
| 2026-12-07 | CHA @ TOR | ML | CHA ML | 32.5% | 31.5% | ▼ en contra | -0.96 | — | 10 | ❌ L | -1.00 |
| 2026-12-07 | CHA @ TOR | Spread | CHA +6.5 | +6.5 | +6.5 | = sin mov. | -0.00 | OFF_MARKET | 34 | ✅ W | +0.86 |
| 2026-12-07 | CHA @ TOR | Total | Over 210.5 | 210.5 | 207.5 | ▼ en contra | -3.00 | RLM | 83 | ✅ W | +0.91 |
| 2026-12-07 | MIA @ IND | ML | IND ML | 52.2% | 54.3% | ▲ a favor | +2.07 | RLM | 35 | ✅ W | +0.84 |
| 2026-12-07 | MIA @ IND | Spread | MIA +1.5 | +1.5 | +2.5 | ▼ en contra | -1.00 | OFF_MARKET | 56 | ❌ L | -1.00 |
| 2026-12-07 | MIA @ IND | Total | Under 236.5 | 236.5 | 235.5 | ▲ a favor | +1.00 | RLM | 32 | ❌ L | -1.00 |
| 2026-12-06 | SAC @ DEN | ML | SAC ML | 14.7% | 13.7% | ▼ en contra | -0.98 | — | 5 | ❌ L | -1.00 |
| 2026-12-06 | SAC @ DEN | Spread | SAC +14.5 | +14.5 | +14.5 | = sin mov. | -0.00 | OFF_MARKET | 49 | ✅ W | +0.91 |
| 2026-12-06 | SAC @ DEN | Total | Under 228.5 | 228.5 | 230.5 | ▼ en contra | -2.00 | — | 44 | ✅ W | +0.91 |
| 2026-12-06 | LAC @ MIN | ML | MIN ML | 71.3% | 65.6% | ▼ en contra | -5.66 | RLM | 90 | ✅ W | +0.35 |
| 2026-12-06 | LAC @ MIN | Spread | MIN -7.5 | -7.5 | -5.5 | ▼ en contra | -2.00 | OFF_MARKET | 47 | ❌ L | -1.00 |
| 2026-12-06 | LAC @ MIN | Total | Under 221.5 | 221.5 | 219.5 | ▲ a favor | +2.00 | OFF_MARKET,RLM | 20 | ✅ W | +0.91 |
| 2026-12-06 | LAL @ OKC | ML | OKC ML | 44.7% | 52.7% | ▲ a favor | +8.07 | RLM | 21 | ❌ L | -1.00 |
| 2026-12-06 | LAL @ OKC | Spread | OKC +2.5 | +2.5 | -1.5 | ▲ a favor | +4.00 | OFF_MARKET,RLM | 18 | ❌ L | -1.00 |
| 2026-12-06 | LAL @ OKC | Total | Under 223.5 | 223.5 | 222.5 | ▲ a favor | +1.00 | RLM | 25 | ❌ L | -1.00 |
| 2026-12-06 | ORL @ CLE | ML | ORL ML | 42.7% | 50.4% | ▲ a favor | +7.75 | OFF_MARKET,RLM | 26 | ✅ W | +1.25 |
| 2026-12-06 | ORL @ CLE | Spread | ORL +3.5 | +3.5 | +1.5 | ▲ a favor | +2.00 | OFF_MARKET,RLM | 33 | ✅ W | +0.87 |
| 2026-12-06 | ORL @ CLE | Total | Over 221.5 | 221.5 | 222.5 | ▲ a favor | +1.00 | OFF_MARKET | 73 | ✅ W | +0.91 |
| 2026-12-06 | WSH @ NY | ML | WSH ML | 20.4% | 20.8% | = sin mov. | +0.45 | RLM | 9 | ✅ W | +3.71 |
| 2026-12-06 | WSH @ NY | Spread | WSH +12.5 | +12.5 | +10.5 | ▲ a favor | +2.00 | OFF_MARKET | 61 | ✅ W | +0.91 |
| 2026-12-06 | WSH @ NY | Total | Over 215.5 | 215.5 | 217.5 | ▲ a favor | +2.00 | — | 82 | ✅ W | +0.91 |
| 2026-12-06 | MIL @ UTAH | ML | MIL ML | 42.9% | 42.7% | = sin mov. | -0.18 | — | 45 | ❌ L | -1.00 |
| 2026-12-06 | MIL @ UTAH | Spread | MIL +3.5 | +3.5 | +3.5 | = sin mov. | -0.00 | — | 52 | ❌ L | -1.00 |
| 2026-12-06 | MIL @ UTAH | Total | Under 232.5 | 232.5 | 231.5 | ▲ a favor | +1.00 | OFF_MARKET,RLM | 46 | ❌ L | -1.00 |
| 2026-12-06 | PHX @ HOU | ML | HOU ML | 76.7% | 78.2% | ▲ a favor | +1.54 | — | 94 | ✅ W | +0.25 |
| 2026-12-06 | PHX @ HOU | Spread | HOU -9.5 | -9.5 | -9.5 | = sin mov. | +0.00 | OFF_MARKET | 63 | ✅ W | +0.93 |
| 2026-12-06 | PHX @ HOU | Total | Over 220.5 | 220.5 | 220.5 | = sin mov. | +0.00 | — | 77 | ✅ W | +0.91 |
| 2026-12-05 | MEM @ POR | ML | POR ML | 64.6% | 60.4% | ▼ en contra | -4.18 | GRADUAL,RLM | 84 | ❌ L | -1.00 |
| 2026-12-05 | MEM @ POR | Spread | POR -4.5 | -4.5 | -3.5 | ▼ en contra | -1.00 | OFF_MARKET,RLM | 60 | ❌ L | -1.00 |
| 2026-12-05 | MEM @ POR | Total | Under 224.5 | 224.5 | 222.5 | ▲ a favor | +2.00 | OFF_MARKET,RLM | 32 | ✅ W | +0.93 |
| 2026-12-05 | BOS @ DET | ML | DET ML | 42.8% | 34.2% | ▼ en contra | -8.62 | GRADUAL,RLM | 21 | ❌ L | -1.00 |
| 2026-12-05 | BOS @ DET | Spread | DET +2.5 | +2.5 | +5.5 | ▼ en contra | -3.00 | RLM | 42 | ❌ L | -1.00 |
| 2026-12-05 | BOS @ DET | Total | Under 207.5 | 207.5 | 207.5 | = sin mov. | -0.00 | — | 20 | ❌ L | -1.00 |
| 2026-12-04 | SA @ DAL | ML | SA ML | 72.6% | 73.5% | ▲ a favor | +0.91 | — | 91 | ✅ W | +0.32 |
| 2026-12-04 | SA @ DAL | Spread | SA -8.5 | -8.5 | -8.5 | = sin mov. | -0.00 | OFF_MARKET | 56 | ❌ L | -1.00 |
| 2026-12-04 | SA @ DAL | Total | Over 222.5 | 222.5 | 224.5 | ▲ a favor | +2.00 | — | 77 | ✅ W | +0.93 |
| 2026-12-04 | PHI @ ATL | ML | ATL ML | 46.8% | 48.9% | ▲ a favor | +2.06 | — | 18 | ✅ W | +1.05 |
| 2026-12-04 | PHI @ ATL | Spread | ATL +1.5 | +1.5 | +1.5 | = sin mov. | +0.00 | GRADUAL,OFF_MARKET | 23 | ✅ W | +0.94 |
| 2026-12-04 | PHI @ ATL | Total | Under 229.5 | 229.5 | 227.5 | ▲ a favor | +2.00 | GRADUAL,RLM | 38 | ✅ W | +0.88 |
| 2026-12-03 | UTAH @ POR | ML | POR ML | 77.7% | — | … pendiente | — | — | 87 | ✅ W | +0.24 |
| 2026-12-03 | UTAH @ POR | Spread | POR -10.5 | -10.5 | — | … pendiente | — | — | 39 | ❌ L | -1.00 |
| 2026-12-03 | UTAH @ POR | Total | Under 225.5 | 225.5 | — | … pendiente | — | — | 40 | ❌ L | -1.00 |
| 2026-12-03 | CLE @ CHI | ML | CHI ML | 40.7% | — | … pendiente | — | — | 43 | ❌ L | -1.00 |
| 2026-12-03 | CLE @ CHI | Spread | CHI +3.5 | +3.5 | — | … pendiente | — | — | 63 | ❌ L | -1.00 |
| 2026-12-03 | CLE @ CHI | Total | Over 236.5 | 236.5 | — | … pendiente | — | — | 54 | ❌ L | -1.00 |
| 2026-12-03 | WSH @ MIA | ML | MIA ML | 78.6% | — | … pendiente | — | — | 90 | ✅ W | +0.22 |
| 2026-12-03 | WSH @ MIA | Spread | MIA -10.5 | -10.5 | — | … pendiente | — | — | 58 | ❌ L | -1.00 |
| 2026-12-03 | WSH @ MIA | Total | Under 231.5 | 231.5 | — | … pendiente | — | — | 41 | ❌ L | -1.00 |
| 2026-12-02 | MIN @ LAC | ML | MIN ML | 65.7% | — | … pendiente | — | — | — | ✅ W | +0.46 |
| 2026-12-02 | MIN @ LAC | Spread | MIN -5.5 | -5.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-12-02 | MIN @ LAC | Total | Over 214.5 | 214.5 | — | … pendiente | — | — | — | ✅ W | +0.93 |
| 2026-12-01 | MIN @ POR | ML | MIN ML | 43.8% | — | … pendiente | — | — | — | ✅ W | +1.19 |
| 2026-12-01 | MIN @ POR | Spread | MIN +3.5 | +3.5 | — | … pendiente | — | RLM | — | ✅ W | +0.91 |
| 2026-12-01 | MIN @ POR | Total | Under 221.5 | 221.5 | — | … pendiente | — | RLM | — | ✅ W | +0.87 |
| 2026-12-01 | UTAH @ GS | ML | UTAH ML | 38.3% | — | … pendiente | — | — | — | ✅ W | +1.51 |
| 2026-12-01 | UTAH @ GS | Spread | UTAH +4.5 | +4.5 | — | … pendiente | — | OFF_MARKET,RLM | — | ✅ W | +0.91 |
| 2026-12-01 | UTAH @ GS | Total | Over 215.5 | 215.5 | — | … pendiente | — | — | — | ✅ W | +0.91 |
| 2026-12-01 | LAC @ PHX | ML | LAC ML | 32.8% | — | … pendiente | — | — | — | ✅ W | +1.93 |
| 2026-12-01 | LAC @ PHX | Spread | LAC +6.5 | +6.5 | — | … pendiente | — | — | — | ✅ W | +0.89 |
| 2026-12-01 | LAC @ PHX | Total | Under 221.5 | 221.5 | — | … pendiente | — | — | — | ✅ W | +0.91 |
| 2026-12-01 | TOR @ HOU | ML | TOR ML | 33.2% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-12-01 | TOR @ HOU | Spread | HOU -6.5 | -6.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-12-01 | TOR @ HOU | Total | Over 214.5 | 214.5 | — | … pendiente | — | — | — | ✅ W | +0.89 |
| 2026-12-01 | NY @ CHI | ML | CHI ML | 27.7% | — | … pendiente | — | — | — | ✅ W | +2.47 |
| 2026-12-01 | NY @ CHI | Spread | CHI +7.5 | +7.5 | — | … pendiente | — | — | — | ✅ W | +0.91 |
| 2026-12-01 | NY @ CHI | Total | Over 220.5 | 220.5 | — | … pendiente | — | — | — | ✅ W | +0.88 |
| 2026-12-01 | ATL @ MIA | ML | ATL ML | 45.7% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-12-01 | ATL @ MIA | Spread | ATL +2.5 | +2.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-12-01 | ATL @ MIA | Total | Under 236.5 | 236.5 | — | … pendiente | — | — | — | ✅ W | +0.93 |
| 2026-12-01 | IND @ CLE | ML | CLE ML | 58.8% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-12-01 | IND @ CLE | Spread | CLE -3.5 | -3.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-12-01 | IND @ CLE | Total | Under 236.5 | 236.5 | — | … pendiente | — | — | — | ✅ W | +0.91 |
| 2026-12-01 | MEM @ PHI | ML | MEM ML | 33.8% | — | … pendiente | — | RLM | — | ❌ L | -1.00 |
| 2026-12-01 | MEM @ PHI | Spread | MEM +5.5 | +5.5 | — | … pendiente | — | RLM | — | ❌ L | -1.00 |
| 2026-12-01 | MEM @ PHI | Total | Over 228.5 | 228.5 | — | … pendiente | — | OFF_MARKET,RLM | — | ❌ L | -1.00 |
| 2026-11-30 | NO @ SAC | ML | NO ML | 56.3% | — | … pendiente | — | OFF_MARKET | — | ✅ W | +0.70 |
| 2026-11-30 | NO @ SAC | Spread | NO -2.5 | -2.5 | — | … pendiente | — | — | — | ✅ W | +0.87 |
| 2026-11-30 | NO @ SAC | Total | Under 227.5 | 227.5 | — | … pendiente | — | — | — | ✅ W | +0.95 |
| 2026-11-30 | BOS @ DAL | ML | DAL ML | 42.8% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-30 | BOS @ DAL | Spread | DAL +3.5 | +3.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-30 | BOS @ DAL | Total | Under 216.5 | 216.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-30 | SA @ MIL | ML | SA ML | 84.1% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-30 | SA @ MIL | Spread | SA -13.5 | -13.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-30 | SA @ MIL | Total | Under 224.5 | 224.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-30 | LAL @ HOU | ML | HOU ML | 68.1% | — | … pendiente | — | — | — | ✅ W | +0.41 |
| 2026-11-30 | LAL @ HOU | Spread | HOU -6.5 | -6.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-30 | LAL @ HOU | Total | Over 221.5 | 221.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-30 | OKC @ BKN | ML | BKN ML | 26.0% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-30 | OKC @ BKN | Spread | OKC -8.5 | -8.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-30 | OKC @ BKN | Total | Over 225.5 | 225.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-30 | DEN @ DET | ML | DEN ML | 46.8% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-30 | DEN @ DET | Spread | DEN +1.5 | +1.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-30 | DEN @ DET | Total | Over 218.5 | 218.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-30 | WSH @ CHA | ML | CHA ML | 57.3% | — | … pendiente | — | — | — | ✅ W | +0.68 |
| 2026-11-30 | WSH @ CHA | Spread | CHA -3.5 | -3.5 | — | … pendiente | — | — | — | ✅ W | +0.96 |
| 2026-11-30 | WSH @ CHA | Total | Over 214.5 | 214.5 | — | … pendiente | — | — | — | ✅ W | +0.91 |
| 2026-11-29 | MIN @ SAC | ML | MIN ML | 73.4% | — | … pendiente | — | — | — | ✅ W | +0.31 |
| 2026-11-29 | MIN @ SAC | Spread | MIN -7.5 | -7.5 | — | … pendiente | — | OFF_MARKET | — | ✅ W | +0.87 |
| 2026-11-29 | MIN @ SAC | Total | Under 220.5 | 220.5 | — | … pendiente | — | RLM | — | ✅ W | +0.91 |
| 2026-11-29 | LAC @ GS | ML | GS ML | 57.3% | — | … pendiente | — | RLM | — | ✅ W | +0.68 |
| 2026-11-29 | LAC @ GS | Spread | GS -2.5 | -2.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-29 | LAC @ GS | Total | Over 216.5 | 216.5 | — | … pendiente | — | RLM | — | ❌ L | -1.00 |
| 2026-11-29 | ATL @ NY | ML | ATL ML | 32.5% | — | … pendiente | — | RLM | — | ✅ W | +1.96 |
| 2026-11-29 | ATL @ NY | Spread | NY -5.5 | -5.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-29 | ATL @ NY | Total | Under 217.5 | 217.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-29 | DEN @ TOR | ML | TOR ML | 39.7% | — | … pendiente | — | RLM | — | ✅ W | +1.42 |
| 2026-11-29 | DEN @ TOR | Spread | TOR +3.5 | +3.5 | — | … pendiente | — | OFF_MARKET,RLM | — | ✅ W | +0.91 |
| 2026-11-29 | DEN @ TOR | Total | Over 223.5 | 223.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-29 | NO @ POR | ML | POR ML | 78.7% | — | … pendiente | — | — | — | ✅ W | +0.22 |
| 2026-11-29 | NO @ POR | Spread | POR -10.5 | -10.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-29 | NO @ POR | Total | Under 229.5 | 229.5 | — | … pendiente | — | RLM | — | ✅ W | +0.93 |
| 2026-11-29 | ORL @ DET | ML | ORL ML | 36.3% | — | … pendiente | — | — | — | ✅ W | +1.64 |
| 2026-11-29 | ORL @ DET | Spread | ORL +4.5 | +4.5 | — | … pendiente | — | OFF_MARKET | — | ✅ W | +0.91 |
| 2026-11-29 | ORL @ DET | Total | Over 208.5 | 208.5 | — | … pendiente | — | RLM | — | ✅ W | +0.91 |
| 2026-11-29 | PHX @ UTAH | ML | PHX ML | 64.3% | — | … pendiente | — | RLM | — | ❌ L | -1.00 |
| 2026-11-29 | PHX @ UTAH | Spread | PHX -4.5 | -4.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-29 | PHX @ UTAH | Total | Under 222.5 | 222.5 | — | … pendiente | — | RLM | — | ✅ W | +0.89 |
| 2026-11-29 | BOS @ SA | ML | SA ML | 63.6% | — | … pendiente | — | RLM | — | ✅ W | +0.51 |
| 2026-11-29 | BOS @ SA | Spread | SA -4.5 | -4.5 | — | … pendiente | — | OFF_MARKET,RLM | — | ✅ W | +0.89 |
| 2026-11-29 | BOS @ SA | Total | Under 213.5 | 213.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-29 | LAL @ MEM | ML | MEM ML | 39.0% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-29 | LAL @ MEM | Spread | MEM +3.5 | +3.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-29 | LAL @ MEM | Total | Under 228.5 | 228.5 | — | … pendiente | — | RLM | — | ✅ W | +0.91 |
| 2026-11-29 | MIA @ CLE | ML | MIA ML | 50.6% | — | … pendiente | — | — | — | ✅ W | +0.90 |
| 2026-11-29 | MIA @ CLE | Spread | CLE +1.5 | +1.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-29 | MIA @ CLE | Total | Under 239.5 | 239.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-28 | PHI @ HOU | ML | PHI ML | 18.8% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-28 | PHI @ HOU | Spread | PHI +12.5 | +12.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-28 | PHI @ HOU | Total | Over 219.5 | 219.5 | — | … pendiente | — | — | — | ✅ W | +0.87 |
| 2026-11-28 | IND @ CHI | ML | IND ML | 42.8% | — | … pendiente | — | RLM | — | ❌ L | -1.00 |
| 2026-11-28 | IND @ CHI | Spread | IND +3.5 | +3.5 | — | … pendiente | — | OFF_MARKET,RLM | — | ✅ W | +0.84 |
| 2026-11-28 | IND @ CHI | Total | Under 234.5 | 234.5 | — | … pendiente | — | — | — | ✅ W | +0.89 |
| 2026-11-28 | OKC @ MIL | ML | MIL ML | 18.5% | — | … pendiente | — | — | — | ✅ W | +4.20 |
| 2026-11-28 | OKC @ MIL | Spread | OKC -11.5 | -11.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-28 | OKC @ MIL | Total | Under 228.5 | 228.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-28 | BKN @ CHA | ML | BKN ML | 32.3% | — | … pendiente | — | — | — | ✅ W | +1.97 |
| 2026-11-28 | BKN @ CHA | Spread | BKN +5.5 | +5.5 | — | … pendiente | — | OFF_MARKET | — | ✅ W | +0.95 |
| 2026-11-28 | BKN @ CHA | Total | Over 212.5 | 212.5 | — | … pendiente | — | — | — | ✅ W | +0.93 |
| 2026-11-28 | ORL @ WSH | ML | WSH ML | 39.2% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-28 | ORL @ WSH | Spread | WSH +3.5 | +3.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-28 | ORL @ WSH | Total | Over 219.5 | 219.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-27 | DEN @ UTAH | ML | UTAH ML | 25.5% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-27 | DEN @ UTAH | Spread | DEN -9.5 | -9.5 | — | … pendiente | — | OFF_MARKET | — | ✅ W | +0.91 |
| 2026-11-27 | DEN @ UTAH | Total | Over 228.5 | 228.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-27 | GS @ POR | ML | GS ML | 25.6% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-27 | GS @ POR | Spread | POR -8.5 | -8.5 | — | … pendiente | — | OFF_MARKET,RLM | — | ✅ W | +0.93 |
| 2026-11-27 | GS @ POR | Total | Over 220.5 | 220.5 | — | … pendiente | — | RLM | — | ❌ L | -1.00 |
| 2026-11-27 | LAL @ SA | ML | SA ML | 64.6% | — | … pendiente | — | RLM | — | ✅ W | +0.49 |
| 2026-11-27 | LAL @ SA | Spread | SA -6.5 | -6.5 | — | … pendiente | — | OFF_MARKET | — | ❌ L | -1.00 |
| 2026-11-27 | LAL @ SA | Total | Under 225.5 | 225.5 | — | … pendiente | — | RLM | — | ✅ W | +0.95 |
| 2026-11-27 | NO @ LAC | ML | NO ML | 40.7% | — | … pendiente | — | GRADUAL,RLM | — | ✅ W | +1.36 |
| 2026-11-27 | NO @ LAC | Spread | NO +3.5 | +3.5 | — | … pendiente | — | RLM | — | ✅ W | +0.88 |
| 2026-11-27 | NO @ LAC | Total | Under 231.5 | 231.5 | — | … pendiente | — | — | — | ✅ W | +0.91 |
| 2026-11-27 | DAL @ PHX | ML | DAL ML | 43.7% | — | … pendiente | — | — | — | ✅ W | +1.20 |
| 2026-11-27 | DAL @ PHX | Spread | DAL +2.5 | +2.5 | — | … pendiente | — | OFF_MARKET,RLM | — | ✅ W | +0.94 |
| 2026-11-27 | DAL @ PHX | Total | Under 227.5 | 227.5 | — | … pendiente | — | RLM | — | ✅ W | +0.91 |
| 2026-11-27 | MEM @ MIN | ML | MIN ML | 57.2% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-27 | MEM @ MIN | Spread | MIN -3.5 | -3.5 | — | … pendiente | — | OFF_MARKET | — | ❌ L | -1.00 |
| 2026-11-27 | MEM @ MIN | Total | Over 220.5 | 220.5 | — | … pendiente | — | RLM | — | ✅ W | +0.93 |
| 2026-11-27 | ATL @ BOS | ML | ATL ML | 24.8% | — | … pendiente | — | — | — | ✅ W | +2.88 |
| 2026-11-27 | ATL @ BOS | Spread | ATL +9.5 | +9.5 | — | … pendiente | — | OFF_MARKET | — | ✅ W | +0.91 |
| 2026-11-27 | ATL @ BOS | Total | Under 220.5 | 220.5 | — | … pendiente | — | GRADUAL,RLM | — | ✅ W | +0.95 |
| 2026-11-27 | BKN @ TOR | ML | BKN ML | 26.1% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-27 | BKN @ TOR | Spread | TOR -7.5 | -7.5 | — | … pendiente | — | OFF_MARKET,RLM | — | ✅ W | +0.87 |
| 2026-11-27 | BKN @ TOR | Total | Over 220.5 | 220.5 | — | … pendiente | — | RLM | — | ✅ W | +0.94 |
| 2026-11-27 | MIL @ DET | ML | MIL ML | 20.4% | — | … pendiente | — | RLM | — | ❌ L | -1.00 |
| 2026-11-27 | MIL @ DET | Spread | MIL +11.5 | +11.5 | — | … pendiente | — | RLM | — | ❌ L | -1.00 |
| 2026-11-27 | MIL @ DET | Total | Under 220.5 | 220.5 | — | … pendiente | — | RLM | — | ✅ W | +0.91 |
| 2026-11-27 | PHI @ IND | ML | IND ML | 38.3% | — | … pendiente | — | OFF_MARKET,RLM | — | ❌ L | -1.00 |
| 2026-11-27 | PHI @ IND | Spread | IND +4.5 | +4.5 | — | … pendiente | — | OFF_MARKET,RLM | — | ❌ L | -1.00 |
| 2026-11-27 | PHI @ IND | Total | Over 234.5 | 234.5 | — | … pendiente | — | OFF_MARKET,RLM | — | ❌ L | -1.00 |
| 2026-11-27 | MIA @ NY | ML | NY ML | 60.3% | — | … pendiente | — | RLM | — | ❌ L | -1.00 |
| 2026-11-27 | MIA @ NY | Spread | NY -3.5 | -3.5 | — | … pendiente | — | OFF_MARKET | — | ❌ L | -1.00 |
| 2026-11-27 | MIA @ NY | Total | Over 224.5 | 224.5 | — | … pendiente | — | RLM | — | ❌ L | -1.00 |
| 2026-11-25 | SA @ POR | ML | POR ML | 40.7% | — | … pendiente | — | RLM | — | ✅ W | +1.36 |
| 2026-11-25 | SA @ POR | Spread | POR +4.5 | +4.5 | — | … pendiente | — | OFF_MARKET,RLM | — | ✅ W | +0.91 |
| 2026-11-25 | SA @ POR | Total | Under 238.5 | 238.5 | — | … pendiente | — | RLM | — | ✅ W | +0.87 |
| 2026-11-25 | SAC @ GS | ML | SAC ML | 32.1% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-25 | SAC @ GS | Spread | SAC +5.5 | +5.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-25 | SAC @ GS | Total | Under 217.5 | 217.5 | — | … pendiente | — | RLM | — | ❌ L | -1.00 |
| 2026-11-25 | PHX @ HOU | ML | PHX ML | 22.9% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-25 | PHX @ HOU | Spread | HOU -10.5 | -10.5 | — | … pendiente | — | OFF_MARKET | — | ✅ W | +0.95 |
| 2026-11-25 | PHX @ HOU | Total | Over 223.5 | 223.5 | — | … pendiente | — | RLM | — | ❌ L | -1.00 |
| 2026-11-25 | BKN @ MIL | ML | MIL ML | 50.6% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-25 | BKN @ MIL | Spread | BKN +1.5 | +1.5 | — | … pendiente | — | — | — | ✅ W | +0.85 |
| 2026-11-25 | BKN @ MIL | Total | Over 233.5 | 233.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-25 | LAC @ MEM | ML | LAC ML | 31.5% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-25 | LAC @ MEM | Spread | LAC +6.5 | +6.5 | — | … pendiente | — | OFF_MARKET | — | ❌ L | -1.00 |
| 2026-11-25 | LAC @ MEM | Total | Over 229.5 | 229.5 | — | … pendiente | — | RLM | — | ❌ L | -1.00 |
| 2026-11-25 | CLE @ NY | ML | CLE ML | 33.6% | — | … pendiente | — | OFF_MARKET,RLM | — | ❌ L | -1.00 |
| 2026-11-25 | CLE @ NY | Spread | CLE +5.5 | +5.5 | — | … pendiente | — | OFF_MARKET,RLM | — | ❌ L | -1.00 |
| 2026-11-25 | CLE @ NY | Total | Over 220.5 | 220.5 | — | … pendiente | — | OFF_MARKET,RLM | — | ✅ W | +0.91 |
| 2026-11-25 | MIN @ OKC | ML | MIN ML | 43.7% | — | … pendiente | — | — | — | ✅ W | +1.20 |
| 2026-11-25 | MIN @ OKC | Spread | MIN +2.5 | +2.5 | — | … pendiente | — | OFF_MARKET | — | ✅ W | +0.95 |
| 2026-11-25 | MIN @ OKC | Total | Over 223.5 | 223.5 | — | … pendiente | — | OFF_MARKET,RLM | — | ❌ L | -1.00 |
| 2026-11-25 | CHI @ CHA | ML | CHI ML | 41.7% | — | … pendiente | — | — | — | ✅ W | +1.30 |
| 2026-11-25 | CHI @ CHA | Spread | CHI +3.5 | +3.5 | — | … pendiente | — | — | — | ✅ W | +0.87 |
| 2026-11-25 | CHI @ CHA | Total | Over 221.5 | 221.5 | — | … pendiente | — | RLM | — | ❌ L | -1.00 |
| 2026-11-25 | MIA @ PHI | ML | MIA ML | 40.7% | — | … pendiente | — | OFF_MARKET,RLM | — | ❌ L | -1.00 |
| 2026-11-25 | MIA @ PHI | Spread | MIA +3.5 | +3.5 | — | … pendiente | — | OFF_MARKET | — | ❌ L | -1.00 |
| 2026-11-25 | MIA @ PHI | Total | Over 238.5 | 238.5 | — | … pendiente | — | OFF_MARKET,RLM | — | ❌ L | -1.00 |
| 2026-11-24 | DAL @ DEN | ML | DAL ML | 25.6% | — | … pendiente | — | RLM | — | ✅ W | +2.75 |
| 2026-11-24 | DAL @ DEN | Spread | DAL +8.5 | +8.5 | — | … pendiente | — | OFF_MARKET,STEAM | — | ✅ W | +0.91 |
| 2026-11-24 | DAL @ DEN | Total | Under 238.5 | 238.5 | — | … pendiente | — | OFF_MARKET,RLM,STEAM | — | ✅ W | +0.87 |
| 2026-11-24 | BOS @ WSH | ML | WSH ML | 38.4% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-24 | BOS @ WSH | Spread | WSH +5.5 | +5.5 | — | … pendiente | — | OFF_MARKET,RLM | — | ❌ L | -1.00 |
| 2026-11-24 | BOS @ WSH | Total | Under 230.5 | 230.5 | — | … pendiente | — | RLM | — | ❌ L | -1.00 |
| 2026-11-24 | DET @ ORL | ML | DET ML | 56.3% | — | … pendiente | — | — | — | ✅ W | +0.70 |
| 2026-11-24 | DET @ ORL | Spread | DET -2.5 | -2.5 | — | … pendiente | — | — | — | ✅ W | +0.92 |
| 2026-11-24 | DET @ ORL | Total | Over 213.5 | 213.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-23 | SA @ SAC | ML | SAC ML | 20.4% | — | … pendiente | — | GRADUAL,INFO,RLM | — | ❌ L | -1.00 |
| 2026-11-23 | SA @ SAC | Spread | SA -10.5 | -10.5 | — | … pendiente | — | INFO,OFF_MARKET,RLM | — | ✅ W | +0.87 |
| 2026-11-23 | SA @ SAC | Total | Under 223.5 | 223.5 | — | … pendiente | — | RLM,STEAM | — | ❌ L | -1.00 |
| 2026-11-23 | UTAH @ LAL | ML | UTAH ML | 14.6% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-23 | UTAH @ LAL | Spread | UTAH +13.5 | +13.5 | — | … pendiente | — | OFF_MARKET | — | ❌ L | -1.00 |
| 2026-11-23 | UTAH @ LAL | Total | Over 224.5 | 224.5 | — | … pendiente | — | RLM | — | ❌ L | -1.00 |
| 2026-11-23 | LAC @ HOU | ML | LAC ML | 16.8% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-23 | LAC @ HOU | Spread | LAC +12.5 | +12.5 | — | … pendiente | — | OFF_MARKET,RLM,STEAM | — | ✅ W | +0.91 |
| 2026-11-23 | LAC @ HOU | Total | Over 223.5 | 223.5 | — | … pendiente | — | RLM | — | ❌ L | -1.00 |
| 2026-11-23 | CLE @ CHI | ML | CHI ML | 26.0% | — | … pendiente | — | — | — | ✅ W | +2.70 |
| 2026-11-23 | CLE @ CHI | Spread | CHI +8.5 | +8.5 | — | … pendiente | — | — | — | ✅ W | +0.91 |
| 2026-11-23 | CLE @ CHI | Total | Over 241.5 | 241.5 | — | … pendiente | — | RLM | — | ❌ L | -1.00 |
| 2026-11-23 | PHX @ NO | ML | PHX ML | 58.4% | — | … pendiente | — | — | — | ✅ W | +0.65 |
| 2026-11-23 | PHX @ NO | Spread | PHX -3.5 | -3.5 | — | … pendiente | — | OFF_MARKET | — | ✅ W | +0.95 |
| 2026-11-23 | PHX @ NO | Total | Under 233.5 | 233.5 | — | … pendiente | — | RLM | — | ❌ L | -1.00 |
| 2026-11-23 | BKN @ MIN | ML | BKN ML | 17.3% | — | … pendiente | — | RLM | — | ❌ L | -1.00 |
| 2026-11-23 | BKN @ MIN | Spread | MIN -11.5 | -11.5 | — | … pendiente | — | OFF_MARKET,RLM,STEAM | — | ✅ W | +0.87 |
| 2026-11-23 | BKN @ MIN | Total | Under 224.5 | 224.5 | — | … pendiente | — | GRADUAL | — | ❌ L | -1.00 |
| 2026-11-23 | MIL @ TOR | ML | MIL ML | 20.9% | — | … pendiente | — | — | — | ✅ W | +3.60 |
| 2026-11-23 | MIL @ TOR | Spread | MIL +10.5 | +10.5 | — | … pendiente | — | RLM | — | ✅ W | +0.88 |
| 2026-11-23 | MIL @ TOR | Total | Over 222.5 | 222.5 | — | … pendiente | — | — | — | ✅ W | +0.91 |
| 2026-11-23 | OKC @ IND | ML | OKC ML | 63.1% | — | … pendiente | — | STEAM | — | ❌ L | -1.00 |
| 2026-11-23 | OKC @ IND | Spread | OKC -4.5 | -4.5 | — | … pendiente | — | INFO,OFF_MARKET,RLM,STEAM | — | ❌ L | -1.00 |
| 2026-11-23 | OKC @ IND | Total | Over 221.5 | 221.5 | — | … pendiente | — | INFO,RLM | — | ✅ W | +0.87 |
| 2026-11-23 | MEM @ CHA | ML | MEM ML | 57.3% | — | … pendiente | — | — | — | ✅ W | +0.68 |
| 2026-11-23 | MEM @ CHA | Spread | MEM -2.5 | -2.5 | — | … pendiente | — | — | — | ✅ W | +0.89 |
| 2026-11-23 | MEM @ CHA | Total | Over 213.5 | 213.5 | — | … pendiente | — | GRADUAL,OFF_MARKET,RLM | — | ✅ W | +0.88 |
| 2026-11-23 | POR @ PHI | ML | POR ML | 41.6% | — | … pendiente | — | INFO,RLM | — | ✅ W | +1.31 |
| 2026-11-23 | POR @ PHI | Spread | POR +3.5 | +3.5 | — | … pendiente | — | INFO,OFF_MARKET,RLM | — | ✅ W | +0.87 |
| 2026-11-23 | POR @ PHI | Total | Under 231.5 | 231.5 | — | … pendiente | — | RLM | — | ❌ L | -1.00 |
| 2026-11-22 | BOS @ GS | ML | GS ML | 24.9% | — | … pendiente | — | RLM | — | ✅ W | +2.86 |
| 2026-11-22 | BOS @ GS | Spread | BOS -8.5 | -8.5 | — | … pendiente | — | RLM,STEAM | — | ❌ L | -1.00 |
| 2026-11-22 | BOS @ GS | Total | Over 210.5 | 210.5 | — | … pendiente | — | GRADUAL,RLM | — | ❌ L | -1.00 |
| 2026-11-22 | IND @ NY | ML | IND ML | 25.6% | — | … pendiente | — | GRADUAL,RLM,STEAM | — | ❌ L | -1.00 |
| 2026-11-22 | IND @ NY | Spread | NY -8.5 | -8.5 | — | … pendiente | — | INFO | — | ❌ L | -1.00 |
| 2026-11-22 | IND @ NY | Total | Over 213.5 | 213.5 | — | … pendiente | — | RLM | — | ✅ W | +0.91 |
| 2026-11-22 | DAL @ UTAH | ML | DAL ML | 50.2% | — | … pendiente | — | GRADUAL,RLM | — | ✅ W | +0.91 |
| 2026-11-22 | DAL @ UTAH | Spread | DAL -1.5 | -1.5 | — | … pendiente | — | INFO,RLM,STEAM | — | ✅ W | +0.98 |
| 2026-11-22 | DAL @ UTAH | Total | Under 225.5 | 225.5 | — | … pendiente | — | INFO | — | ❌ L | -1.00 |
| 2026-11-22 | DEN @ CHI | ML | CHI ML | 22.3% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-22 | DEN @ CHI | Spread | DEN -9.5 | -9.5 | — | … pendiente | — | STEAM | — | ❌ L | -1.00 |
| 2026-11-22 | DEN @ CHI | Total | Under 235.5 | 235.5 | — | … pendiente | — | RLM | — | ❌ L | -1.00 |
| 2026-11-22 | ORL @ WSH | ML | ORL ML | 64.4% | — | … pendiente | — | RLM | — | ❌ L | -1.00 |
| 2026-11-22 | ORL @ WSH | Spread | ORL -4.5 | -4.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-22 | ORL @ WSH | Total | Over 219.5 | 219.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-22 | OKC @ MIA | ML | OKC ML | 40.2% | — | … pendiente | — | GRADUAL,INFO | — | ❌ L | -1.00 |
| 2026-11-22 | OKC @ MIA | Spread | OKC +3.5 | +3.5 | — | … pendiente | — | INFO,STEAM | — | ❌ L | -1.00 |
| 2026-11-22 | OKC @ MIA | Total | Over 231.5 | 231.5 | — | … pendiente | — | INFO | — | ✅ W | +0.93 |
| 2026-11-22 | DET @ ATL | ML | DET ML | 54.3% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-22 | DET @ ATL | Spread | DET -1.5 | -1.5 | — | … pendiente | — | STEAM | — | ❌ L | -1.00 |
| 2026-11-22 | DET @ ATL | Total | Over 223.5 | 223.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-21 | BOS @ SAC | ML | SAC ML | 14.7% | — | … pendiente | — | INFO | — | ✅ W | +5.54 |
| 2026-11-21 | BOS @ SAC | Spread | SAC +13.5 | +13.5 | — | … pendiente | — | INFO,RLM,STEAM | — | ✅ W | +0.88 |
| 2026-11-21 | BOS @ SAC | Total | Over 217.5 | 217.5 | — | … pendiente | — | RLM,STEAM | — | ❌ L | -1.00 |
| 2026-11-21 | LAC @ DAL | ML | LAC ML | 34.3% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-21 | LAC @ DAL | Spread | LAC +5.5 | +5.5 | — | … pendiente | — | RLM,STEAM | — | ❌ L | -1.00 |
| 2026-11-21 | LAC @ DAL | Total | Over 230.5 | 230.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-21 | MEM @ MIN | ML | MEM ML | 32.5% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-21 | MEM @ MIN | Spread | MEM +6.5 | +6.5 | — | … pendiente | — | STEAM | — | ❌ L | -1.00 |
| 2026-11-21 | MEM @ MIN | Total | Under 228.5 | 228.5 | — | … pendiente | — | — | — | ✅ W | +0.94 |
| 2026-11-21 | NO @ SA | ML | NO ML | 9.6% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-21 | NO @ SA | Spread | NO +18.5 | +18.5 | — | … pendiente | — | INFO,RLM | — | ❌ L | -1.00 |
| 2026-11-21 | NO @ SA | Total | Over 228.5 | 228.5 | — | … pendiente | — | INFO | — | ❌ L | -1.00 |
| 2026-11-21 | POR @ NY | ML | POR ML | 35.8% | — | … pendiente | — | INFO,RLM | — | ❌ L | -1.00 |
| 2026-11-21 | POR @ NY | Spread | POR +5.5 | +5.5 | — | … pendiente | — | INFO,RLM,STEAM | — | ✅ W | +0.84 |
| 2026-11-21 | POR @ NY | Total | Under 216.5 | 216.5 | — | … pendiente | — | INFO,RLM | — | ✅ W | +0.93 |
| 2026-11-21 | MIL @ PHI | ML | MIL ML | 18.8% | — | … pendiente | — | RLM | — | ❌ L | -1.00 |
| 2026-11-21 | MIL @ PHI | Spread | PHI -11.5 | -11.5 | — | … pendiente | — | RLM,STEAM | — | ❌ L | -1.00 |
| 2026-11-21 | MIL @ PHI | Total | Over 228.5 | 228.5 | — | … pendiente | — | STEAM | — | ✅ W | +0.88 |
| 2026-11-20 | HOU @ DEN | ML | HOU ML | 43.7% | — | … pendiente | — | STEAM | — | ❌ L | -1.00 |
| 2026-11-20 | HOU @ DEN | Spread | HOU +3.5 | +3.5 | — | … pendiente | — | INFO,RLM | — | ❌ L | -1.00 |
| 2026-11-20 | HOU @ DEN | Total | Over 227.5 | 227.5 | — | … pendiente | — | RLM | — | ✅ W | +0.87 |
| 2026-11-20 | SAC @ LAL | ML | SAC ML | 13.2% | — | … pendiente | — | RLM | — | ❌ L | -1.00 |
| 2026-11-20 | SAC @ LAL | Spread | SAC +14.5 | +14.5 | — | … pendiente | — | — | — | ✅ W | +0.91 |
| 2026-11-20 | SAC @ LAL | Total | Over 228.5 | 228.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-20 | PHX @ UTAH | ML | PHX ML | 62.2% | — | … pendiente | — | — | — | ✅ W | +0.54 |
| 2026-11-20 | PHX @ UTAH | Spread | PHX -4.5 | -4.5 | — | … pendiente | — | — | — | ✅ W | +0.91 |
| 2026-11-20 | PHX @ UTAH | Total | Over 224.5 | 224.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-20 | NO @ OKC | ML | NO ML | 17.7% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-20 | NO @ OKC | Spread | OKC -11.5 | -11.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-20 | NO @ OKC | Total | Over 228.5 | 228.5 | — | … pendiente | — | RLM,STEAM | — | ✅ W | +0.87 |
| 2026-11-20 | WSH @ CHI | ML | CHI ML | 55.7% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-20 | WSH @ CHI | Spread | CHI -2.5 | -2.5 | — | … pendiente | — | RLM,STEAM | — | ❌ L | -1.00 |
| 2026-11-20 | WSH @ CHI | Total | Over 240.5 | 240.5 | — | … pendiente | — | GRADUAL | — | ❌ L | -1.00 |
| 2026-11-20 | IND @ CLE | ML | CLE ML | 68.3% | — | … pendiente | — | GRADUAL | — | ✅ W | +0.41 |
| 2026-11-20 | IND @ CLE | Spread | CLE -7.5 | -7.5 | — | … pendiente | — | RLM,STEAM | — | ✅ W | +0.94 |
| 2026-11-20 | IND @ CLE | Total | Over 234.5 | 234.5 | — | … pendiente | — | RLM | — | ✅ W | +0.88 |
| 2026-11-20 | ORL @ BKN | ML | BKN ML | 35.8% | — | … pendiente | — | GRADUAL | — | ❌ L | -1.00 |
| 2026-11-20 | ORL @ BKN | Spread | BKN +5.5 | +5.5 | — | … pendiente | — | STEAM | — | ✅ W | +0.94 |
| 2026-11-20 | ORL @ BKN | Total | Over 222.5 | 222.5 | — | … pendiente | — | — | — | ✅ W | +0.88 |
| 2026-11-20 | TOR @ DET | ML | TOR ML | 28.5% | — | … pendiente | — | — | — | ✅ W | +2.37 |
| 2026-11-20 | TOR @ DET | Spread | TOR +8.5 | +8.5 | — | … pendiente | — | RLM,STEAM | — | ✅ W | +0.88 |
| 2026-11-20 | TOR @ DET | Total | Over 215.5 | 215.5 | — | … pendiente | — | RLM,STEAM | — | ❌ L | -1.00 |
| 2026-11-20 | CHA @ ATL | ML | CHA ML | 34.7% | — | … pendiente | — | GRADUAL | — | ❌ L | -1.00 |
| 2026-11-20 | CHA @ ATL | Spread | CHA +5.5 | +5.5 | — | … pendiente | — | STEAM | — | ❌ L | -1.00 |
| 2026-11-20 | CHA @ ATL | Total | Over 218.5 | 218.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-18 | PHX @ SAC | ML | SAC ML | 30.0% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-18 | PHX @ SAC | Spread | PHX -6.5 | -6.5 | — | … pendiente | — | STEAM | — | ✅ W | +0.87 |
| 2026-11-18 | PHX @ SAC | Total | Over 225.5 | 225.5 | — | … pendiente | — | RLM | — | ✅ W | +0.93 |
| 2026-11-18 | UTAH @ LAL | ML | UTAH ML | 21.8% | — | … pendiente | — | INFO | — | ✅ W | +3.41 |
| 2026-11-18 | UTAH @ LAL | Spread | UTAH +10.5 | +10.5 | — | … pendiente | — | INFO,RLM,STEAM | — | ✅ W | +0.85 |
| 2026-11-18 | UTAH @ LAL | Total | Over 228.5 | 228.5 | — | … pendiente | — | INFO | — | ❌ L | -1.00 |
| 2026-11-18 | GS @ DAL | ML | DAL ML | 63.7% | — | … pendiente | — | — | — | ✅ W | +0.51 |
| 2026-11-18 | GS @ DAL | Spread | DAL -4.5 | -4.5 | — | … pendiente | — | — | — | ✅ W | +0.87 |
| 2026-11-18 | GS @ DAL | Total | Over 224.5 | 224.5 | — | … pendiente | — | INFO | — | ❌ L | -1.00 |
| 2026-11-18 | BOS @ DEN | ML | DEN ML | 43.8% | — | … pendiente | — | — | — | ✅ W | +1.19 |
| 2026-11-18 | BOS @ DEN | Spread | DEN +2.5 | +2.5 | — | … pendiente | — | — | — | ✅ W | +0.88 |
| 2026-11-18 | BOS @ DEN | Total | Over 219.5 | 219.5 | — | … pendiente | — | GRADUAL,RLM | — | ❌ L | -1.00 |
| 2026-11-18 | ATL @ OKC | ML | OKC ML | 70.1% | — | … pendiente | — | RLM | — | ❌ L | -1.00 |
| 2026-11-18 | ATL @ OKC | Spread | OKC -6.5 | -6.5 | — | … pendiente | — | RLM,STEAM | — | ❌ L | -1.00 |
| 2026-11-18 | ATL @ OKC | Total | Under 228.5 | 228.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-18 | DET @ NO | ML | NO ML | 30.3% | — | … pendiente | — | INFO,RLM | — | ❌ L | -1.00 |
| 2026-11-18 | DET @ NO | Spread | NO +6.5 | +6.5 | — | … pendiente | — | INFO,RLM,STEAM | — | ❌ L | -1.00 |
| 2026-11-18 | DET @ NO | Total | Over 227.5 | 227.5 | — | … pendiente | — | INFO,RLM | — | ✅ W | +0.93 |
| 2026-11-18 | CHI @ BKN | ML | BKN ML | 57.9% | — | … pendiente | — | STEAM | — | ❌ L | -1.00 |
| 2026-11-18 | CHI @ BKN | Spread | BKN -2.5 | -2.5 | — | … pendiente | — | STEAM | — | ❌ L | -1.00 |
| 2026-11-18 | CHI @ BKN | Total | Over 237.5 | 237.5 | — | … pendiente | — | — | — | ✅ W | +0.94 |
| 2026-11-18 | WSH @ TOR | ML | TOR ML | 68.5% | — | … pendiente | — | INFO,RLM,STEAM | — | ❌ L | -1.00 |
| 2026-11-18 | WSH @ TOR | Spread | TOR -6.5 | -6.5 | — | … pendiente | — | INFO,RLM,STEAM | — | ❌ L | -1.00 |
| 2026-11-18 | WSH @ TOR | Total | Over 227.5 | 227.5 | — | … pendiente | — | INFO,RLM,STEAM | — | ❌ L | -1.00 |
| 2026-11-18 | HOU @ IND | ML | HOU ML | 72.3% | — | … pendiente | — | — | — | ✅ W | +0.33 |
| 2026-11-18 | HOU @ IND | Spread | HOU -7.5 | -7.5 | — | … pendiente | — | INFO,STEAM | — | ✅ W | +0.89 |
| 2026-11-18 | HOU @ IND | Total | Over 225.5 | 225.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-18 | MEM @ CLE | ML | MEM ML | 36.3% | — | … pendiente | — | RLM | — | ✅ W | +1.64 |
| 2026-11-18 | MEM @ CLE | Spread | MEM +4.5 | +4.5 | — | … pendiente | — | — | — | ✅ W | +0.94 |
| 2026-11-18 | MEM @ CLE | Total | Over 234.5 | 234.5 | — | … pendiente | — | INFO | — | ✅ W | +0.89 |
| 2026-11-18 | MIL @ MIA | ML | MIL ML | 15.0% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-18 | MIL @ MIA | Spread | MIA -12.5 | -12.5 | — | … pendiente | — | INFO,RLM,STEAM | — | ❌ L | -1.00 |
| 2026-11-18 | MIL @ MIA | Total | Over 236.5 | 236.5 | — | … pendiente | — | INFO,RLM | — | ✅ W | +0.94 |
| 2026-11-18 | PHI @ ORL | ML | PHI ML | 52.7% | — | … pendiente | — | GRADUAL,INFO,RLM,STEAM | — | ✅ W | +0.82 |
| 2026-11-18 | PHI @ ORL | Spread | PHI -1.5 | -1.5 | — | … pendiente | — | INFO,RLM,STEAM | — | ✅ W | +0.94 |
| 2026-11-18 | PHI @ ORL | Total | Over 223.5 | 223.5 | — | … pendiente | — | GRADUAL,RLM | — | ✅ W | +0.94 |
| 2026-11-17 | CHA @ LAL | ML | CHA ML | 27.6% | — | … pendiente | — | RLM | — | ❌ L | -1.00 |
| 2026-11-17 | CHA @ LAL | Spread | CHA +7.5 | +7.5 | — | … pendiente | — | RLM,STEAM | — | ✅ W | +0.95 |
| 2026-11-17 | CHA @ LAL | Total | Over 221.5 | 221.5 | — | … pendiente | — | INFO,STEAM | — | ✅ W | +0.95 |
| 2026-11-17 | UTAH @ LAC | ML | LAC ML | 67.7% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-17 | UTAH @ LAC | Spread | LAC -6.5 | -6.5 | — | … pendiente | — | STEAM | — | ❌ L | -1.00 |
| 2026-11-17 | UTAH @ LAC | Total | Over 225.5 | 225.5 | — | … pendiente | — | — | — | ✅ W | +0.95 |
| 2026-11-17 | DET @ SA | ML | SA ML | 77.7% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-17 | DET @ SA | Spread | SA -9.5 | -9.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-17 | DET @ SA | Total | Over 222.5 | 222.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-17 | POR @ MIN | ML | MIN ML | 54.3% | — | … pendiente | — | STEAM | — | ✅ W | +0.77 |
| 2026-11-17 | POR @ MIN | Spread | MIN -1.5 | -1.5 | — | … pendiente | — | INFO,STEAM | — | ❌ L | -1.00 |
| 2026-11-17 | POR @ MIN | Total | Under 228.5 | 228.5 | — | … pendiente | — | INFO,RLM | — | ✅ W | +0.92 |
| 2026-11-17 | NY @ TOR | ML | TOR ML | 43.7% | — | … pendiente | — | INFO,RLM,STEAM | — | ❌ L | -1.00 |
| 2026-11-17 | NY @ TOR | Spread | TOR +2.5 | +2.5 | — | … pendiente | — | INFO,STEAM | — | ❌ L | -1.00 |
| 2026-11-17 | NY @ TOR | Total | Under 215.5 | 215.5 | — | … pendiente | — | RLM | — | ✅ W | +0.86 |
| 2026-11-16 | PHX @ DEN | ML | PHX ML | 21.8% | — | … pendiente | — | — | — | ✅ W | +3.41 |
| 2026-11-16 | PHX @ DEN | Spread | PHX +10.5 | +10.5 | — | … pendiente | — | STEAM | — | ✅ W | +0.86 |
| 2026-11-16 | PHX @ DEN | Total | Over 227.5 | 227.5 | — | … pendiente | — | RLM | — | ❌ L | -1.00 |
| 2026-11-16 | GS @ NO | ML | NO ML | 42.1% | — | … pendiente | — | — | — | ✅ W | +1.28 |
| 2026-11-16 | GS @ NO | Spread | NO +3.5 | +3.5 | — | … pendiente | — | STEAM | — | ✅ W | +0.85 |
| 2026-11-16 | GS @ NO | Total | Over 225.5 | 225.5 | — | … pendiente | — | RLM,STEAM | — | ❌ L | -1.00 |
| 2026-11-16 | POR @ MIN | ML | MIN ML | 56.3% | — | … pendiente | — | RLM | — | ✅ W | +0.70 |
| 2026-11-16 | POR @ MIN | Spread | MIN -2.5 | -2.5 | — | … pendiente | — | STEAM | — | ✅ W | +0.91 |
| 2026-11-16 | POR @ MIN | Total | Under 228.5 | 228.5 | — | … pendiente | — | RLM | — | ✅ W | +0.91 |
| 2026-11-16 | HOU @ MIA | ML | MIA ML | 41.7% | — | … pendiente | — | GRADUAL,RLM | — | ✅ W | +1.30 |
| 2026-11-16 | HOU @ MIA | Spread | MIA +3.5 | +3.5 | — | … pendiente | — | INFO,STEAM | — | ✅ W | +0.88 |
| 2026-11-16 | HOU @ MIA | Total | Over 229.5 | 229.5 | — | … pendiente | — | STEAM | — | ✅ W | +0.95 |
| 2026-11-16 | PHI @ BKN | ML | BKN ML | 33.0% | — | … pendiente | — | GRADUAL,RLM | — | ❌ L | -1.00 |
| 2026-11-16 | PHI @ BKN | Spread | BKN +5.5 | +5.5 | — | … pendiente | — | INFO,RLM,STEAM | — | ❌ L | -1.00 |
| 2026-11-16 | PHI @ BKN | Total | Over 225.5 | 225.5 | — | … pendiente | — | RLM | — | ✅ W | +0.95 |
| 2026-11-16 | CHI @ CLE | ML | CHI ML | 23.3% | — | … pendiente | — | RLM | — | ❌ L | -1.00 |
| 2026-11-16 | CHI @ CLE | Spread | CLE -9.5 | -9.5 | — | … pendiente | — | STEAM | — | ✅ W | +0.91 |
| 2026-11-16 | CHI @ CLE | Total | Over 241.5 | 241.5 | — | … pendiente | — | STEAM | — | ❌ L | -1.00 |
| 2026-11-16 | MEM @ WSH | ML | WSH ML | 36.6% | — | … pendiente | — | RLM | — | ❌ L | -1.00 |
| 2026-11-16 | MEM @ WSH | Spread | MEM -4.5 | -4.5 | — | … pendiente | — | RLM,STEAM | — | ✅ W | +0.85 |
| 2026-11-16 | MEM @ WSH | Total | Over 230.5 | 230.5 | — | … pendiente | — | STEAM | — | ✅ W | +0.91 |
| 2026-11-16 | ORL @ BOS | ML | ORL ML | 24.0% | — | … pendiente | — | RLM | — | ✅ W | +3.00 |
| 2026-11-16 | ORL @ BOS | Spread | BOS -8.5 | -8.5 | — | … pendiente | — | STEAM | — | ❌ L | -1.00 |
| 2026-11-16 | ORL @ BOS | Total | Over 210.5 | 210.5 | — | … pendiente | — | STEAM | — | ✅ W | +0.89 |
| 2026-11-15 | OKC @ SAC | ML | SAC ML | 20.8% | — | … pendiente | — | INFO | — | ❌ L | -1.00 |
| 2026-11-15 | OKC @ SAC | Spread | OKC -10.5 | -10.5 | — | … pendiente | — | INFO,STEAM | — | ✅ W | +0.91 |
| 2026-11-15 | OKC @ SAC | Total | Over 222.5 | 222.5 | — | … pendiente | — | INFO | — | ✅ W | +0.93 |
| 2026-11-15 | ATL @ MIL | ML | ATL ML | 72.5% | — | … pendiente | — | — | — | ✅ W | +0.32 |
| 2026-11-15 | ATL @ MIL | Spread | ATL -7.5 | -7.5 | — | … pendiente | — | STEAM | — | ❌ L | -1.00 |
| 2026-11-15 | ATL @ MIL | Total | Under 234.5 | 234.5 | — | … pendiente | — | — | — | ✅ W | +0.92 |
| 2026-11-15 | HOU @ WSH | ML | HOU ML | 75.1% | — | … pendiente | — | GRADUAL,RLM | — | ✅ W | +0.28 |
| 2026-11-15 | HOU @ WSH | Spread | HOU -8.5 | -8.5 | — | … pendiente | — | STEAM | — | ✅ W | +0.89 |
| 2026-11-15 | HOU @ WSH | Total | Over 222.5 | 222.5 | — | … pendiente | — | — | — | ✅ W | +0.87 |
| 2026-11-15 | DAL @ BOS | ML | DAL ML | 15.2% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-15 | DAL @ BOS | Spread | DAL +13.5 | +13.5 | — | … pendiente | — | INFO | — | ❌ L | -1.00 |
| 2026-11-15 | DAL @ BOS | Total | Over 219.5 | 219.5 | — | … pendiente | — | — | — | ✅ W | +0.93 |
| 2026-11-15 | NY @ TOR | ML | TOR ML | 36.9% | — | … pendiente | — | RLM,STEAM | — | ❌ L | -1.00 |
| 2026-11-15 | NY @ TOR | Spread | TOR +4.5 | +4.5 | — | … pendiente | — | STEAM | — | ✅ W | +0.87 |
| 2026-11-15 | NY @ TOR | Total | Over 217.5 | 217.5 | — | … pendiente | — | — | — | ✅ W | +0.91 |
| 2026-11-15 | SA @ UTAH | ML | UTAH ML | 10.1% | — | … pendiente | — | RLM | — | ❌ L | -1.00 |
| 2026-11-15 | SA @ UTAH | Spread | SA -16.5 | -16.5 | — | … pendiente | — | RLM,STEAM | — | ❌ L | -1.00 |
| 2026-11-15 | SA @ UTAH | Total | Over 225.5 | 225.5 | — | … pendiente | — | INFO | — | ❌ L | -1.00 |
| 2026-11-15 | CHA @ LAC | ML | LAC ML | 49.1% | — | … pendiente | — | RLM | — | ✅ W | +0.95 |
| 2026-11-15 | CHA @ LAC | Spread | LAC +1.5 | +1.5 | — | … pendiente | — | INFO | — | ✅ W | +0.85 |
| 2026-11-15 | CHA @ LAC | Total | Over 214.5 | 214.5 | — | … pendiente | — | RLM | — | ✅ W | +0.91 |
| 2026-11-15 | LAL @ PHX | ML | PHX ML | 41.6% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-15 | LAL @ PHX | Spread | PHX +2.5 | +2.5 | — | … pendiente | — | STEAM | — | ❌ L | -1.00 |
| 2026-11-15 | LAL @ PHX | Total | Over 228.5 | 228.5 | — | … pendiente | — | STEAM | — | ✅ W | +0.89 |
| 2026-11-15 | IND @ PHI | ML | PHI ML | 70.1% | — | … pendiente | — | GRADUAL | — | ✅ W | +0.37 |
| 2026-11-15 | IND @ PHI | Spread | PHI -7.5 | -7.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-15 | IND @ PHI | Total | Under 225.5 | 225.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-14 | BKN @ MEM | ML | BKN ML | 40.0% | — | … pendiente | — | GRADUAL,INFO,RLM | — | ❌ L | -1.00 |
| 2026-11-14 | BKN @ MEM | Spread | BKN +3.5 | +3.5 | — | … pendiente | — | INFO,RLM,STEAM | — | ❌ L | -1.00 |
| 2026-11-14 | BKN @ MEM | Total | Over 228.5 | 228.5 | — | … pendiente | — | INFO,RLM | — | ✅ W | +0.93 |
| 2026-11-14 | CHI @ MIN | ML | MIN ML | 86.7% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-14 | CHI @ MIN | Spread | MIN -15.5 | -15.5 | — | … pendiente | — | INFO | — | ❌ L | -1.00 |
| 2026-11-14 | CHI @ MIN | Total | Under 235.5 | 235.5 | — | … pendiente | — | INFO,RLM | — | ✅ W | +0.87 |
| 2026-11-14 | DET @ MIA | ML | MIA ML | 36.9% | — | … pendiente | — | INFO,RLM | — | ✅ W | +1.60 |
| 2026-11-14 | DET @ MIA | Spread | MIA +4.5 | +4.5 | — | … pendiente | — | INFO,STEAM | — | ✅ W | +0.95 |
| 2026-11-14 | DET @ MIA | Total | Over 228.5 | 228.5 | — | … pendiente | — | — | — | ✅ W | +0.88 |
| 2026-11-14 | DAL @ CLE | ML | CLE ML | 49.1% | — | … pendiente | — | INFO,RLM,STEAM | — | ✅ W | +0.95 |
| 2026-11-14 | DAL @ CLE | Spread | CLE +1.5 | +1.5 | — | … pendiente | — | INFO,RLM,STEAM | — | ✅ W | +0.85 |
| 2026-11-14 | DAL @ CLE | Total | Over 231.5 | 231.5 | — | … pendiente | — | INFO,RLM,STEAM | — | ✅ W | +0.91 |
| 2026-11-14 | DEN @ NO | ML | NO ML | 17.7% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-14 | DEN @ NO | Spread | NO +12.5 | +12.5 | — | … pendiente | — | — | — | ✅ W | +0.89 |
| 2026-11-14 | DEN @ NO | Total | Over 234.5 | 234.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-13 | OKC @ LAC | ML | LAC ML | 30.0% | — | … pendiente | — | INFO,RLM | — | ✅ W | +2.20 |
| 2026-11-13 | OKC @ LAC | Spread | LAC +7.5 | +7.5 | — | … pendiente | — | INFO | — | ✅ W | +0.85 |
| 2026-11-13 | OKC @ LAC | Total | Over 221.5 | 221.5 | — | … pendiente | — | — | — | ✅ W | +0.87 |
| 2026-11-13 | POR @ SAC | ML | SAC ML | 20.8% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-13 | POR @ SAC | Spread | POR -9.5 | -9.5 | — | … pendiente | — | STEAM | — | ✅ W | +0.87 |
| 2026-11-13 | POR @ SAC | Total | Under 228.5 | 228.5 | — | … pendiente | — | — | — | ✅ W | +0.93 |
| 2026-11-13 | GS @ SA | ML | SA ML | 80.4% | — | … pendiente | — | — | — | ✅ W | +0.19 |
| 2026-11-13 | GS @ SA | Spread | SA -10.5 | -10.5 | — | … pendiente | — | RLM,STEAM | — | ✅ W | +0.85 |
| 2026-11-13 | GS @ SA | Total | Under 236.5 | 236.5 | — | … pendiente | — | GRADUAL,RLM,STEAM | — | ✅ W | +0.87 |
| 2026-11-13 | UTAH @ HOU | ML | UTAH ML | 10.6% | — | … pendiente | — | RLM | — | ❌ L | -1.00 |
| 2026-11-13 | UTAH @ HOU | Spread | HOU -15.5 | -15.5 | — | … pendiente | — | RLM,STEAM | — | ❌ L | -1.00 |
| 2026-11-13 | UTAH @ HOU | Total | Over 220.5 | 220.5 | — | … pendiente | — | — | — | ✅ W | +0.89 |
| 2026-11-13 | ATL @ CHI | ML | ATL ML | 70.6% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-13 | ATL @ CHI | Spread | ATL -6.5 | -6.5 | — | … pendiente | — | STEAM | — | ❌ L | -1.00 |
| 2026-11-13 | ATL @ CHI | Total | Under 246.5 | 246.5 | — | … pendiente | — | — | — | ✅ W | +0.89 |
| 2026-11-13 | CLE @ MIA | ML | CLE ML | 46.8% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-13 | CLE @ MIA | Spread | CLE +1.5 | +1.5 | — | … pendiente | — | STEAM | — | ❌ L | -1.00 |
| 2026-11-13 | CLE @ MIA | Total | Over 237.5 | 237.5 | — | … pendiente | — | INFO,RLM | — | ✅ W | +0.91 |
| 2026-11-13 | MEM @ NO | ML | NO ML | 44.9% | — | … pendiente | — | INFO | — | ❌ L | -1.00 |
| 2026-11-13 | MEM @ NO | Spread | NO +2.5 | +2.5 | — | … pendiente | — | INFO | — | ❌ L | -1.00 |
| 2026-11-13 | MEM @ NO | Total | Over 237.5 | 237.5 | — | … pendiente | — | INFO | — | ✅ W | +0.95 |
| 2026-11-13 | MIL @ ORL | ML | MIL ML | 24.9% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-13 | MIL @ ORL | Spread | ORL -8.5 | -8.5 | — | … pendiente | — | STEAM | — | ❌ L | -1.00 |
| 2026-11-13 | MIL @ ORL | Total | Over 224.5 | 224.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-13 | NY @ IND | ML | NY ML | 53.2% | — | … pendiente | — | GRADUAL | — | ❌ L | -1.00 |
| 2026-11-13 | NY @ IND | Spread | NY -2.5 | -2.5 | — | … pendiente | — | STEAM | — | ❌ L | -1.00 |
| 2026-11-13 | NY @ IND | Total | Under 233.5 | 233.5 | — | … pendiente | — | RLM | — | ✅ W | +0.91 |
| 2026-11-12 | CHA @ PHX | ML | PHX ML | 66.9% | — | … pendiente | — | RLM | — | ✅ W | +0.44 |
| 2026-11-12 | CHA @ PHX | Spread | PHX -6.5 | -6.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-12 | CHA @ PHX | Total | Over 214.5 | 214.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-12 | DAL @ MIN | ML | MIN ML | 66.3% | — | … pendiente | — | — | — | ✅ W | +0.45 |
| 2026-11-12 | DAL @ MIN | Spread | MIN -5.5 | -5.5 | — | … pendiente | — | — | — | ✅ W | +0.88 |
| 2026-11-12 | DAL @ MIN | Total | Over 225.5 | 225.5 | — | … pendiente | — | — | — | ✅ W | +0.89 |
| 2026-11-12 | DET @ WSH | ML | DET ML | 78.6% | — | … pendiente | — | — | — | ✅ W | +0.22 |
| 2026-11-12 | DET @ WSH | Spread | DET -10.5 | -10.5 | — | … pendiente | — | STEAM | — | ❌ L | -1.00 |
| 2026-11-12 | DET @ WSH | Total | Over 220.5 | 220.5 | — | … pendiente | — | GRADUAL | — | ✅ W | +0.89 |
| 2026-11-12 | TOR @ PHI | ML | TOR ML | 29.9% | — | … pendiente | — | RLM | — | ❌ L | -1.00 |
| 2026-11-12 | TOR @ PHI | Spread | TOR +7.5 | +7.5 | — | … pendiente | — | RLM,STEAM | — | ❌ L | -1.00 |
| 2026-11-12 | TOR @ PHI | Total | Over 223.5 | 223.5 | — | … pendiente | — | — | — | ✅ W | +0.87 |
| 2026-11-11 | OKC @ POR | ML | OKC ML | 54.6% | — | … pendiente | — | INFO,RLM | — | ❌ L | -1.00 |
| 2026-11-11 | OKC @ POR | Spread | OKC -2.5 | -2.5 | — | … pendiente | — | INFO,RLM | — | ❌ L | -1.00 |
| 2026-11-11 | OKC @ POR | Total | Under 225.5 | 225.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-11 | GS @ HOU | ML | HOU ML | 62.8% | — | … pendiente | — | GRADUAL | — | ✅ W | +0.53 |
| 2026-11-11 | GS @ HOU | Spread | HOU -5.5 | -5.5 | — | … pendiente | — | RLM,STEAM | — | ✅ W | +0.91 |
| 2026-11-11 | GS @ HOU | Total | Over 222.5 | 222.5 | — | … pendiente | — | RLM,STEAM | — | ✅ W | +0.91 |
| 2026-11-11 | ORL @ UTAH | ML | UTAH ML | 38.4% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-11 | ORL @ UTAH | Spread | UTAH +4.5 | +4.5 | — | … pendiente | — | INFO,STEAM | — | ❌ L | -1.00 |
| 2026-11-11 | ORL @ UTAH | Total | Over 214.5 | 214.5 | — | … pendiente | — | RLM,STEAM | — | ✅ W | +0.91 |
| 2026-11-11 | BKN @ NO | ML | NO ML | 60.0% | — | … pendiente | — | GRADUAL,INFO,RLM | — | ❌ L | -1.00 |
| 2026-11-11 | BKN @ NO | Spread | NO -4.5 | -4.5 | — | … pendiente | — | INFO,RLM,STEAM | — | ❌ L | -1.00 |
| 2026-11-11 | BKN @ NO | Total | Under 230.5 | 230.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-11 | DEN @ MEM | ML | DEN ML | 59.9% | — | … pendiente | — | — | — | ✅ W | +0.60 |
| 2026-11-11 | DEN @ MEM | Spread | DEN -3.5 | -3.5 | — | … pendiente | — | STEAM | — | ✅ W | +0.87 |
| 2026-11-11 | DEN @ MEM | Total | Over 229.5 | 229.5 | — | … pendiente | — | — | — | ✅ W | +0.93 |
| 2026-11-11 | LAL @ MIL | ML | MIL ML | 14.7% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-11 | LAL @ MIL | Spread | LAL -14.5 | -14.5 | — | … pendiente | — | STEAM | — | ❌ L | -1.00 |
| 2026-11-11 | LAL @ MIL | Total | Over 228.5 | 228.5 | — | … pendiente | — | RLM,STEAM | — | ✅ W | +0.89 |
| 2026-11-11 | SA @ CHI | ML | SA ML | 83.8% | — | … pendiente | — | STEAM | — | ✅ W | +0.15 |
| 2026-11-11 | SA @ CHI | Spread | SA -15.5 | -15.5 | — | … pendiente | — | STEAM | — | ❌ L | -1.00 |
| 2026-11-11 | SA @ CHI | Total | Under 238.5 | 238.5 | — | … pendiente | — | GRADUAL,INFO | — | ❌ L | -1.00 |
| 2026-11-11 | BOS @ TOR | ML | TOR ML | 33.8% | — | … pendiente | — | GRADUAL,RLM | — | ❌ L | -1.00 |
| 2026-11-11 | BOS @ TOR | Spread | TOR +5.5 | +5.5 | — | … pendiente | — | RLM,STEAM | — | ✅ W | +0.93 |
| 2026-11-11 | BOS @ TOR | Total | Over 215.5 | 215.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-11 | CLE @ NY | ML | NY ML | 61.6% | — | … pendiente | — | GRADUAL | — | ❌ L | -1.00 |
| 2026-11-11 | CLE @ NY | Spread | NY -3.5 | -3.5 | — | … pendiente | — | STEAM | — | ❌ L | -1.00 |
| 2026-11-11 | CLE @ NY | Total | Over 221.5 | 221.5 | — | … pendiente | — | — | — | ✅ W | +0.89 |
| 2026-11-11 | WSH @ IND | ML | IND ML | 59.1% | — | … pendiente | — | RLM | — | ✅ W | +0.62 |
| 2026-11-11 | WSH @ IND | Spread | IND -4.5 | -4.5 | — | … pendiente | — | STEAM | — | ✅ W | +0.95 |
| 2026-11-11 | WSH @ IND | Total | Under 226.5 | 226.5 | — | … pendiente | — | RLM,STEAM | — | ✅ W | +0.94 |
| 2026-11-10 | OKC @ POR | ML | OKC ML | 52.7% | — | … pendiente | — | GRADUAL | — | ❌ L | -1.00 |
| 2026-11-10 | OKC @ POR | Spread | OKC -1.5 | -1.5 | — | … pendiente | — | STEAM | — | ❌ L | -1.00 |
| 2026-11-10 | OKC @ POR | Total | Under 226.5 | 226.5 | — | … pendiente | — | RLM,STEAM | — | ✅ W | +0.88 |
| 2026-11-10 | ORL @ SAC | ML | SAC ML | 37.3% | — | … pendiente | — | RLM,STEAM | — | ❌ L | -1.00 |
| 2026-11-10 | ORL @ SAC | Spread | SAC +5.5 | +5.5 | — | … pendiente | — | RLM,STEAM | — | ❌ L | -1.00 |
| 2026-11-10 | ORL @ SAC | Total | Over 221.5 | 221.5 | — | … pendiente | — | RLM | — | ❌ L | -1.00 |
| 2026-11-10 | LAC @ PHX | ML | LAC ML | 39.2% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-10 | LAC @ PHX | Spread | LAC +3.5 | +3.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-10 | LAC @ PHX | Total | Over 224.5 | 224.5 | — | … pendiente | — | RLM | — | ✅ W | +0.93 |
| 2026-11-10 | MIA @ UTAH | ML | UTAH ML | 25.0% | — | … pendiente | — | INFO,RLM,STEAM | — | ❌ L | -1.00 |
| 2026-11-10 | MIA @ UTAH | Spread | UTAH +10.5 | +10.5 | — | … pendiente | — | INFO,RLM,STEAM | — | ✅ W | +0.91 |
| 2026-11-10 | MIA @ UTAH | Total | Under 227.5 | 227.5 | — | … pendiente | — | RLM,STEAM | — | ✅ W | +0.91 |
| 2026-11-10 | BOS @ PHI | ML | PHI ML | 50.0% | — | … pendiente | — | RLM | — | ❌ L | -1.00 |
| 2026-11-10 | BOS @ PHI | Spread | BOS +1.5 | +1.5 | — | … pendiente | — | INFO | — | ✅ W | +0.83 |
| 2026-11-10 | BOS @ PHI | Total | Over 215.5 | 215.5 | — | … pendiente | — | STEAM | — | ✅ W | +0.88 |
| 2026-11-10 | MIL @ NY | ML | NY ML | 88.1% | — | … pendiente | — | RLM | — | ✅ W | +0.09 |
| 2026-11-10 | MIL @ NY | Spread | NY -15.5 | -15.5 | — | … pendiente | — | INFO | — | ✅ W | +0.91 |
| 2026-11-10 | MIL @ NY | Total | Over 219.5 | 219.5 | — | … pendiente | — | GRADUAL,RLM | — | ❌ L | -1.00 |
| 2026-11-09 | NO @ GS | ML | NO ML | 18.3% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-09 | NO @ GS | Spread | NO +11.5 | +11.5 | — | … pendiente | — | STEAM | — | ❌ L | -1.00 |
| 2026-11-09 | NO @ GS | Total | Over 228.5 | 228.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-09 | SA @ PHX | ML | SA ML | 70.9% | — | … pendiente | — | — | — | ✅ W | +0.36 |
| 2026-11-09 | SA @ PHX | Spread | SA -8.5 | -8.5 | — | … pendiente | — | STEAM | — | ✅ W | +0.91 |
| 2026-11-09 | SA @ PHX | Total | Under 226.5 | 226.5 | — | … pendiente | — | INFO | — | ✅ W | +0.91 |
| 2026-11-09 | DEN @ HOU | ML | DEN ML | 40.1% | — | … pendiente | — | INFO | — | ❌ L | -1.00 |
| 2026-11-09 | DEN @ HOU | Spread | DEN +4.5 | +4.5 | — | … pendiente | — | INFO,RLM,STEAM | — | ❌ L | -1.00 |
| 2026-11-09 | DEN @ HOU | Total | Over 222.5 | 222.5 | — | … pendiente | — | INFO,RLM | — | ❌ L | -1.00 |
| 2026-11-09 | IND @ DAL | ML | DAL ML | 63.1% | — | … pendiente | — | — | — | ✅ W | +0.52 |
| 2026-11-09 | IND @ DAL | Spread | DAL -4.5 | -4.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-09 | IND @ DAL | Total | Under 227.5 | 227.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-08 | MIA @ SAC | ML | SAC ML | 26.8% | — | … pendiente | — | GRADUAL | — | ❌ L | -1.00 |
| 2026-11-08 | MIA @ SAC | Spread | SAC +8.5 | +8.5 | — | … pendiente | — | INFO,RLM,STEAM | — | ✅ W | +0.88 |
| 2026-11-08 | MIA @ SAC | Total | Under 238.5 | 238.5 | — | … pendiente | — | — | — | ✅ W | +0.88 |
| 2026-11-08 | NO @ LAC | ML | LAC ML | 47.8% | — | … pendiente | — | — | — | ✅ W | +1.01 |
| 2026-11-08 | NO @ LAC | Spread | LAC +1.5 | +1.5 | — | … pendiente | — | — | — | ✅ W | +0.91 |
| 2026-11-08 | NO @ LAC | Total | Under 229.5 | 229.5 | — | … pendiente | — | RLM,STEAM | — | ❌ L | -1.00 |
| 2026-11-08 | BOS @ MIL | ML | MIL ML | 16.8% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-08 | BOS @ MIL | Spread | BOS -12.5 | -12.5 | — | … pendiente | — | INFO,STEAM | — | ✅ W | +0.91 |
| 2026-11-08 | BOS @ MIL | Total | Over 222.5 | 222.5 | — | … pendiente | — | RLM,STEAM | — | ❌ L | -1.00 |
| 2026-11-08 | BKN @ DAL | ML | BKN ML | 26.5% | — | … pendiente | — | GRADUAL,STEAM | — | ❌ L | -1.00 |
| 2026-11-08 | BKN @ DAL | Spread | BKN +8.5 | +8.5 | — | … pendiente | — | INFO,RLM,STEAM | — | ❌ L | -1.00 |
| 2026-11-08 | BKN @ DAL | Total | Under 219.5 | 219.5 | — | … pendiente | — | RLM,STEAM | — | ❌ L | -1.00 |
| 2026-11-08 | UTAH @ MIN | ML | MIN ML | 81.7% | — | … pendiente | — | — | — | ✅ W | +0.18 |
| 2026-11-08 | UTAH @ MIN | Spread | MIN -11.5 | -11.5 | — | … pendiente | — | INFO,STEAM | — | ✅ W | +0.88 |
| 2026-11-08 | UTAH @ MIN | Total | Under 222.5 | 222.5 | — | … pendiente | — | GRADUAL,RLM,STEAM | — | ✅ W | +0.94 |
| 2026-11-08 | LAL @ DET | ML | LAL ML | 37.7% | — | … pendiente | — | INFO | — | ✅ W | +1.55 |
| 2026-11-08 | LAL @ DET | Spread | LAL +4.5 | +4.5 | — | … pendiente | — | INFO,STEAM | — | ✅ W | +0.91 |
| 2026-11-08 | LAL @ DET | Total | Under 222.5 | 222.5 | — | … pendiente | — | INFO,RLM,STEAM | — | ❌ L | -1.00 |
| 2026-11-08 | PHI @ CHI | ML | CHI ML | 25.0% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-08 | PHI @ CHI | Spread | CHI +8.5 | +8.5 | — | … pendiente | — | STEAM | — | ✅ W | +0.94 |
| 2026-11-08 | PHI @ CHI | Total | Under 238.5 | 238.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-07 | SA @ POR | ML | POR ML | 34.3% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-07 | SA @ POR | Spread | SA -5.5 | -5.5 | — | … pendiente | — | STEAM | — | ✅ W | +0.89 |
| 2026-11-07 | SA @ POR | Total | Over 226.5 | 226.5 | — | … pendiente | — | INFO,RLM | — | ✅ W | +0.89 |
| 2026-11-07 | HOU @ PHX | ML | PHX ML | 29.0% | — | … pendiente | — | — | — | ✅ W | +2.31 |
| 2026-11-07 | HOU @ PHX | Spread | PHX +6.5 | +6.5 | — | … pendiente | — | — | — | ✅ W | +0.95 |
| 2026-11-07 | HOU @ PHX | Total | Over 224.5 | 224.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-07 | ORL @ GS | ML | ORL ML | 34.3% | — | … pendiente | — | STEAM | — | ❌ L | -1.00 |
| 2026-11-07 | ORL @ GS | Spread | ORL +5.5 | +5.5 | — | … pendiente | — | INFO,STEAM | — | ❌ L | -1.00 |
| 2026-11-07 | ORL @ GS | Total | Over 222.5 | 222.5 | — | … pendiente | — | STEAM | — | ✅ W | +0.91 |
| 2026-11-07 | NY @ CLE | ML | CLE ML | 36.9% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-07 | NY @ CLE | Spread | CLE +4.5 | +4.5 | — | … pendiente | — | INFO,STEAM | — | ❌ L | -1.00 |
| 2026-11-07 | NY @ CLE | Total | Over 224.5 | 224.5 | — | … pendiente | — | INFO,RLM,STEAM | — | ❌ L | -1.00 |
| 2026-11-07 | WSH @ OKC | ML | OKC ML | 81.2% | — | … pendiente | — | GRADUAL | — | ✅ W | +0.18 |
| 2026-11-07 | WSH @ OKC | Spread | OKC -11.5 | -11.5 | — | … pendiente | — | INFO,STEAM | — | ✅ W | +0.87 |
| 2026-11-07 | WSH @ OKC | Total | Over 222.5 | 222.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-07 | BKN @ ATL | ML | ATL ML | 70.1% | — | … pendiente | — | INFO | — | ✅ W | +0.37 |
| 2026-11-07 | BKN @ ATL | Spread | ATL -6.5 | -6.5 | — | … pendiente | — | INFO,STEAM | — | ❌ L | -1.00 |
| 2026-11-07 | BKN @ ATL | Total | Under 226.5 | 226.5 | — | … pendiente | — | STEAM | — | ❌ L | -1.00 |
| 2026-11-07 | DEN @ IND | ML | DEN ML | 70.0% | — | … pendiente | — | — | — | ✅ W | +0.37 |
| 2026-11-07 | DEN @ IND | Spread | DEN -7.5 | -7.5 | — | … pendiente | — | STEAM | — | ✅ W | +0.94 |
| 2026-11-07 | DEN @ IND | Total | Over 229.5 | 229.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-06 | POR @ LAL | ML | POR ML | 41.7% | — | … pendiente | — | RLM | — | ❌ L | -1.00 |
| 2026-11-06 | POR @ LAL | Spread | POR +3.5 | +3.5 | — | … pendiente | — | RLM,STEAM | — | ❌ L | -1.00 |
| 2026-11-06 | POR @ LAL | Total | Under 238.5 | 238.5 | — | … pendiente | — | RLM | — | ❌ L | -1.00 |
| 2026-11-06 | SA @ SAC | ML | SAC ML | 13.5% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-06 | SA @ SAC | Spread | SA -15.5 | -15.5 | — | … pendiente | — | RLM,STEAM | — | ❌ L | -1.00 |
| 2026-11-06 | SA @ SAC | Total | Over 228.5 | 228.5 | — | … pendiente | — | STEAM | — | ✅ W | +0.91 |
| 2026-11-06 | MIN @ NO | ML | NO ML | 37.3% | — | … pendiente | — | RLM | — | ❌ L | -1.00 |
| 2026-11-06 | MIN @ NO | Spread | NO +5.5 | +5.5 | — | … pendiente | — | RLM,STEAM | — | ❌ L | -1.00 |
| 2026-11-06 | MIN @ NO | Total | Under 229.5 | 229.5 | — | … pendiente | — | — | — | ✅ W | +0.87 |
| 2026-11-06 | OKC @ MEM | ML | OKC ML | 61.7% | — | … pendiente | — | — | — | ✅ W | +0.56 |
| 2026-11-06 | OKC @ MEM | Spread | OKC -4.5 | -4.5 | — | … pendiente | — | STEAM | — | ✅ W | +0.96 |
| 2026-11-06 | OKC @ MEM | Total | Over 224.5 | 224.5 | — | … pendiente | — | — | — | ✅ W | +0.95 |
| 2026-11-06 | TOR @ MIL | ML | TOR ML | 66.6% | — | … pendiente | — | INFO,RLM,STEAM | — | ✅ W | +0.44 |
| 2026-11-06 | TOR @ MIL | Spread | TOR -6.5 | -6.5 | — | … pendiente | — | INFO,RLM,STEAM | — | ✅ W | +0.86 |
| 2026-11-06 | TOR @ MIL | Total | Under 231.5 | 231.5 | — | … pendiente | — | INFO,RLM | — | ✅ W | +0.91 |
| 2026-11-06 | UTAH @ DAL | ML | UTAH ML | 30.9% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-06 | UTAH @ DAL | Spread | DAL -6.5 | -6.5 | — | … pendiente | — | — | — | ✅ W | +0.89 |
| 2026-11-06 | UTAH @ DAL | Total | Under 225.5 | 225.5 | — | … pendiente | — | — | — | ✅ W | +0.91 |
| 2026-11-06 | PHI @ CLE | ML | CLE ML | 52.2% | — | … pendiente | — | GRADUAL | — | ✅ W | +0.83 |
| 2026-11-06 | PHI @ CLE | Spread | CLE -1.5 | -1.5 | — | … pendiente | — | STEAM | — | ✅ W | +0.91 |
| 2026-11-06 | PHI @ CLE | Total | Under 234.5 | 234.5 | — | … pendiente | — | RLM,STEAM | — | ✅ W | +0.87 |
| 2026-11-06 | BOS @ CHA | ML | CHA ML | 22.3% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-06 | BOS @ CHA | Spread | CHA +10.5 | +10.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-06 | BOS @ CHA | Total | Over 207.5 | 207.5 | — | … pendiente | — | STEAM | — | ❌ L | -1.00 |
| 2026-11-06 | WSH @ ATL | ML | ATL ML | 72.6% | — | … pendiente | — | — | — | ✅ W | +0.32 |
| 2026-11-06 | WSH @ ATL | Spread | ATL -8.5 | -8.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-06 | WSH @ ATL | Total | Under 227.5 | 227.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-05 | MIA @ GS | ML | MIA ML | 40.7% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-05 | MIA @ GS | Spread | MIA +3.5 | +3.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-05 | MIA @ GS | Total | Over 235.5 | 235.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-05 | ORL @ PHX | ML | PHX ML | 51.8% | — | … pendiente | — | RLM | — | ✅ W | +0.85 |
| 2026-11-05 | ORL @ PHX | Spread | PHX -1.5 | -1.5 | — | … pendiente | — | — | — | ✅ W | +0.98 |
| 2026-11-05 | ORL @ PHX | Total | Over 222.5 | 222.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-04 | MIA @ LAC | ML | LAC ML | 34.3% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-04 | MIA @ LAC | Spread | LAC +5.5 | +5.5 | — | … pendiente | — | STEAM | — | ✅ W | +0.95 |
| 2026-11-04 | MIA @ LAC | Total | Over 233.5 | 233.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-04 | LAL @ SAC | ML | SAC ML | 17.9% | — | … pendiente | — | RLM | — | ❌ L | -1.00 |
| 2026-11-04 | LAL @ SAC | Spread | LAL -11.5 | -11.5 | — | … pendiente | — | STEAM | — | ✅ W | +0.92 |
| 2026-11-04 | LAL @ SAC | Total | Under 238.5 | 238.5 | — | … pendiente | — | RLM,STEAM | — | ✅ W | +0.87 |
| 2026-11-04 | DAL @ SA | ML | SA ML | 80.8% | — | … pendiente | — | RLM | — | ✅ W | +0.19 |
| 2026-11-04 | DAL @ SA | Spread | SA -11.5 | -11.5 | — | … pendiente | — | STEAM | — | ❌ L | -1.00 |
| 2026-11-04 | DAL @ SA | Total | Under 227.5 | 227.5 | — | … pendiente | — | RLM | — | ✅ W | +0.91 |
| 2026-11-04 | POR @ PHX | ML | PHX ML | 42.8% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-04 | POR @ PHX | Spread | PHX +3.5 | +3.5 | — | … pendiente | — | STEAM | — | ❌ L | -1.00 |
| 2026-11-04 | POR @ PHX | Total | Under 227.5 | 227.5 | — | … pendiente | — | RLM | — | ❌ L | -1.00 |
| 2026-11-04 | TOR @ DEN | ML | TOR ML | 35.6% | — | … pendiente | — | RLM | — | ❌ L | -1.00 |
| 2026-11-04 | TOR @ DEN | Spread | TOR +4.5 | +4.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-04 | TOR @ DEN | Total | Over 231.5 | 231.5 | — | … pendiente | — | RLM | — | ✅ W | +0.91 |
| 2026-11-04 | MIN @ HOU | ML | MIN ML | 28.2% | — | … pendiente | — | RLM | — | ✅ W | +2.41 |
| 2026-11-04 | MIN @ HOU | Spread | MIN +8.5 | +8.5 | — | … pendiente | — | RLM,STEAM | — | ✅ W | +0.86 |
| 2026-11-04 | MIN @ HOU | Total | Over 219.5 | 219.5 | — | … pendiente | — | RLM,STEAM | — | ✅ W | +0.87 |
| 2026-11-04 | CLE @ OKC | ML | OKC ML | 52.3% | — | … pendiente | — | STEAM | — | ✅ W | +0.83 |
| 2026-11-04 | CLE @ OKC | Spread | OKC -1.5 | -1.5 | — | … pendiente | — | RLM,STEAM | — | ✅ W | +0.87 |
| 2026-11-04 | CLE @ OKC | Total | Under 227.5 | 227.5 | — | … pendiente | — | RLM | — | ❌ L | -1.00 |
| 2026-11-04 | CHA @ BKN | ML | BKN ML | 42.9% | — | … pendiente | — | GRADUAL | — | ✅ W | +1.24 |
| 2026-11-04 | CHA @ BKN | Spread | BKN +3.5 | +3.5 | — | … pendiente | — | STEAM | — | ✅ W | +0.88 |
| 2026-11-04 | CHA @ BKN | Total | Under 212.5 | 212.5 | — | … pendiente | — | RLM,STEAM | — | ❌ L | -1.00 |
| 2026-11-04 | CHI @ NY | ML | NY ML | 82.3% | — | … pendiente | — | — | — | ✅ W | +0.17 |
| 2026-11-04 | CHI @ NY | Spread | NY -12.5 | -12.5 | — | … pendiente | — | RLM,STEAM | — | ✅ W | +0.91 |
| 2026-11-04 | CHI @ NY | Total | Under 232.5 | 232.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-04 | MIL @ BOS | ML | MIL ML | 19.6% | — | … pendiente | — | RLM | — | ❌ L | -1.00 |
| 2026-11-04 | MIL @ BOS | Spread | BOS -11.5 | -11.5 | — | … pendiente | — | INFO,RLM,STEAM | — | ❌ L | -1.00 |
| 2026-11-04 | MIL @ BOS | Total | Over 223.5 | 223.5 | — | … pendiente | — | GRADUAL,RLM,STEAM | — | ❌ L | -1.00 |
| 2026-11-04 | ATL @ WSH | ML | ATL ML | 52.9% | — | … pendiente | — | INFO,STEAM | — | ✅ W | +0.81 |
| 2026-11-04 | ATL @ WSH | Spread | ATL -1.5 | -1.5 | — | … pendiente | — | INFO,RLM,STEAM | — | ✅ W | +0.88 |
| 2026-11-04 | ATL @ WSH | Total | Under 233.5 | 233.5 | — | … pendiente | — | GRADUAL,INFO,RLM | — | ✅ W | +0.91 |
| 2026-11-04 | PHI @ DET | ML | DET ML | 53.2% | — | … pendiente | — | GRADUAL,RLM | — | ❌ L | -1.00 |
| 2026-11-04 | PHI @ DET | Spread | DET -2.5 | -2.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-04 | PHI @ DET | Total | Under 217.5 | 217.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-02 | MIA @ LAL | ML | LAL ML | 55.1% | — | … pendiente | — | GRADUAL | — | ✅ W | +0.74 |
| 2026-11-02 | MIA @ LAL | Spread | LAL -2.5 | -2.5 | — | … pendiente | — | RLM,STEAM | — | ✅ W | +0.93 |
| 2026-11-02 | MIA @ LAL | Total | Over 236.5 | 236.5 | — | … pendiente | — | — | — | ✅ W | +0.91 |
| 2026-11-02 | PHX @ GS | ML | PHX ML | 43.7% | — | … pendiente | — | RLM | — | ❌ L | -1.00 |
| 2026-11-02 | PHX @ GS | Spread | PHX +2.5 | +2.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-02 | PHX @ GS | Total | Over 227.5 | 227.5 | — | … pendiente | — | — | — | ✅ W | +0.94 |
| 2026-11-02 | TOR @ LAC | ML | TOR ML | 61.7% | — | … pendiente | — | — | — | ✅ W | +0.56 |
| 2026-11-02 | TOR @ LAC | Spread | TOR -4.5 | -4.5 | — | … pendiente | — | INFO,STEAM | — | ✅ W | +0.94 |
| 2026-11-02 | TOR @ LAC | Total | Over 219.5 | 219.5 | — | … pendiente | — | — | — | ✅ W | +0.91 |
| 2026-11-02 | POR @ DEN | ML | POR ML | 39.0% | — | … pendiente | — | — | — | ✅ W | +1.46 |
| 2026-11-02 | POR @ DEN | Spread | POR +4.5 | +4.5 | — | … pendiente | — | — | — | ✅ W | +0.86 |
| 2026-11-02 | POR @ DEN | Total | Under 231.5 | 231.5 | — | … pendiente | — | — | — | ✅ W | +0.88 |
| 2026-11-02 | BOS @ HOU | ML | BOS ML | 36.9% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-02 | BOS @ HOU | Spread | BOS +4.5 | +4.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-02 | BOS @ HOU | Total | Over 215.5 | 215.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-02 | UTAH @ SA | ML | SA ML | 88.6% | — | … pendiente | — | — | — | ✅ W | +0.08 |
| 2026-11-02 | UTAH @ SA | Spread | SA -16.5 | -16.5 | — | … pendiente | — | — | — | ✅ W | +0.93 |
| 2026-11-02 | UTAH @ SA | Total | Under 227.5 | 227.5 | — | … pendiente | — | RLM | — | ✅ W | +0.95 |
| 2026-11-02 | MIL @ MIN | ML | MIN ML | 77.7% | — | … pendiente | — | — | — | ✅ W | +0.24 |
| 2026-11-02 | MIL @ MIN | Spread | MIN -10.5 | -10.5 | — | … pendiente | — | STEAM | — | ✅ W | +0.87 |
| 2026-11-02 | MIL @ MIN | Total | Under 230.5 | 230.5 | — | … pendiente | — | RLM,STEAM | — | ✅ W | +0.93 |
| 2026-11-02 | NO @ MEM | ML | NO ML | 35.7% | — | … pendiente | — | RLM | — | ✅ W | +1.69 |
| 2026-11-02 | NO @ MEM | Spread | NO +5.5 | +5.5 | — | … pendiente | — | — | — | ✅ W | +0.95 |
| 2026-11-02 | NO @ MEM | Total | Over 232.5 | 232.5 | — | … pendiente | — | RLM | — | ✅ W | +0.94 |
| 2026-11-02 | SAC @ DAL | ML | SAC ML | 25.6% | — | … pendiente | — | GRADUAL,RLM | — | ✅ W | +2.76 |
| 2026-11-02 | SAC @ DAL | Spread | SAC +8.5 | +8.5 | — | … pendiente | — | RLM,STEAM | — | ✅ W | +0.88 |
| 2026-11-02 | SAC @ DAL | Total | Under 231.5 | 231.5 | — | … pendiente | — | — | — | ✅ W | +0.91 |
| 2026-11-02 | ATL @ IND | ML | IND ML | 22.3% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-02 | ATL @ IND | Spread | IND +10.5 | +10.5 | — | … pendiente | — | INFO,STEAM | — | ✅ W | +0.88 |
| 2026-11-02 | ATL @ IND | Total | Over 229.5 | 229.5 | — | … pendiente | — | RLM,STEAM | — | ❌ L | -1.00 |
| 2026-11-02 | BKN @ NY | ML | BKN ML | 12.5% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-02 | BKN @ NY | Spread | NY -14.5 | -14.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-02 | BKN @ NY | Total | Under 218.5 | 218.5 | — | … pendiente | — | RLM | — | ✅ W | +0.93 |
| 2026-11-02 | CHI @ PHI | ML | CHI ML | 19.4% | — | … pendiente | — | RLM | — | ❌ L | -1.00 |
| 2026-11-02 | CHI @ PHI | Spread | PHI -9.5 | -9.5 | — | … pendiente | — | STEAM | — | ✅ W | +0.88 |
| 2026-11-02 | CHI @ PHI | Total | Under 238.5 | 238.5 | — | … pendiente | — | — | — | ✅ W | +0.93 |
| 2026-11-02 | DET @ CHA | ML | CHA ML | 33.2% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-02 | DET @ CHA | Spread | CHA +5.5 | +5.5 | — | … pendiente | — | STEAM | — | ❌ L | -1.00 |
| 2026-11-02 | DET @ CHA | Total | Under 209.5 | 209.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-02 | WSH @ ORL | ML | ORL ML | 58.4% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-02 | WSH @ ORL | Spread | ORL -3.5 | -3.5 | — | … pendiente | — | STEAM | — | ❌ L | -1.00 |
| 2026-11-02 | WSH @ ORL | Total | Under 224.5 | 224.5 | — | … pendiente | — | — | — | ✅ W | +0.91 |
| 2026-11-02 | OKC @ CLE | ML | OKC ML | 39.6% | — | … pendiente | — | — | — | ✅ W | +1.42 |
| 2026-11-02 | OKC @ CLE | Spread | OKC +4.5 | +4.5 | — | … pendiente | — | — | — | ✅ W | +0.86 |
| 2026-11-02 | OKC @ CLE | Total | Under 229.5 | 229.5 | — | … pendiente | — | — | — | ✅ W | +0.91 |
| 2026-11-01 | TOR @ LAL | ML | TOR ML | 42.8% | — | … pendiente | — | GRADUAL,RLM | — | ❌ L | -1.00 |
| 2026-11-01 | TOR @ LAL | Spread | TOR +2.5 | +2.5 | — | … pendiente | — | RLM,STEAM | — | ❌ L | -1.00 |
| 2026-11-01 | TOR @ LAL | Total | Under 225.5 | 225.5 | — | … pendiente | — | RLM,STEAM | — | ❌ L | -1.00 |
| 2026-11-01 | LAC @ GS | ML | GS ML | 55.1% | — | … pendiente | — | — | — | ✅ W | +0.74 |
| 2026-11-01 | LAC @ GS | Spread | GS -2.5 | -2.5 | — | … pendiente | — | STEAM | — | ✅ W | +0.95 |
| 2026-11-01 | LAC @ GS | Total | Over 221.5 | 221.5 | — | … pendiente | — | — | — | ✅ W | +0.87 |
| 2026-11-01 | BKN @ IND | ML | IND ML | 60.4% | — | … pendiente | — | RLM | — | ❌ L | -1.00 |
| 2026-11-01 | BKN @ IND | Spread | IND -3.5 | -3.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-01 | BKN @ IND | Total | Under 231.5 | 231.5 | — | … pendiente | — | — | — | ✅ W | +0.91 |
| 2026-11-01 | BOS @ ORL | ML | ORL ML | 30.9% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-11-01 | BOS @ ORL | Spread | ORL +6.5 | +6.5 | — | … pendiente | — | INFO,STEAM | — | ❌ L | -1.00 |
| 2026-11-01 | BOS @ ORL | Total | Over 220.5 | 220.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-10-31 | OKC @ HOU | ML | OKC ML | 43.7% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-10-31 | OKC @ HOU | Spread | OKC +2.5 | +2.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-10-31 | OKC @ HOU | Total | Under 218.5 | 218.5 | — | … pendiente | — | — | — | ✅ W | +0.91 |
| 2026-10-31 | CLE @ MIL | ML | CLE ML | 75.1% | — | … pendiente | — | — | — | ✅ W | +0.28 |
| 2026-10-31 | CLE @ MIL | Spread | CLE -9.5 | -9.5 | — | … pendiente | — | RLM,STEAM | — | ✅ W | +0.95 |
| 2026-10-31 | CLE @ MIL | Total | Under 236.5 | 236.5 | — | … pendiente | — | RLM,STEAM | — | ❌ L | -1.00 |
| 2026-10-31 | MIN @ SA | ML | MIN ML | 19.6% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-10-31 | MIN @ SA | Spread | MIN +11.5 | +11.5 | — | … pendiente | — | RLM,STEAM | — | ✅ W | +0.95 |
| 2026-10-31 | MIN @ SA | Total | Under 227.5 | 227.5 | — | … pendiente | — | INFO,RLM,STEAM | — | ❌ L | -1.00 |
| 2026-10-31 | SAC @ MEM | ML | SAC ML | 21.8% | — | … pendiente | — | GRADUAL,RLM,STEAM | — | ❌ L | -1.00 |
| 2026-10-31 | SAC @ MEM | Spread | SAC +10.5 | +10.5 | — | … pendiente | — | INFO,RLM,STEAM | — | ❌ L | -1.00 |
| 2026-10-31 | SAC @ MEM | Total | Over 233.5 | 233.5 | — | … pendiente | — | RLM,STEAM | — | ✅ W | +0.91 |
| 2026-10-31 | ATL @ NO | ML | NO ML | 39.6% | — | … pendiente | — | — | — | ✅ W | +1.42 |
| 2026-10-31 | ATL @ NO | Spread | NO +4.5 | +4.5 | — | … pendiente | — | STEAM | — | ✅ W | +0.87 |
| 2026-10-31 | ATL @ NO | Total | Under 239.5 | 239.5 | — | … pendiente | — | STEAM | — | ✅ W | +0.95 |
| 2026-10-31 | PHI @ CHA | ML | CHA ML | 47.8% | — | … pendiente | — | INFO,RLM,STEAM | — | ❌ L | -1.00 |
| 2026-10-31 | PHI @ CHA | Spread | CHA +1.5 | +1.5 | — | … pendiente | — | INFO,RLM,STEAM | — | ❌ L | -1.00 |
| 2026-10-31 | PHI @ CHA | Total | Under 216.5 | 216.5 | — | … pendiente | — | INFO,RLM | — | ✅ W | +0.95 |
| 2026-10-31 | POR @ UTAH | ML | POR ML | 66.4% | — | … pendiente | — | GRADUAL,STEAM | — | ✅ W | +0.44 |
| 2026-10-31 | POR @ UTAH | Spread | POR -6.5 | -6.5 | — | … pendiente | — | STEAM | — | ✅ W | +0.91 |
| 2026-10-31 | POR @ UTAH | Total | Under 231.5 | 231.5 | — | … pendiente | — | STEAM | — | ✅ W | +0.95 |
| 2026-10-30 | DEN @ PHX | ML | PHX ML | 45.7% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-10-30 | DEN @ PHX | Spread | PHX +2.5 | +2.5 | — | … pendiente | — | STEAM | — | ❌ L | -1.00 |
| 2026-10-30 | DEN @ PHX | Total | Under 233.5 | 233.5 | — | … pendiente | — | GRADUAL,RLM | — | ❌ L | -1.00 |
| 2026-10-30 | LAL @ GS | ML | LAL ML | 51.1% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-10-30 | LAL @ GS | Spread | LAL -1.5 | -1.5 | — | … pendiente | — | STEAM | — | ❌ L | -1.00 |
| 2026-10-30 | LAL @ GS | Total | Under 236.5 | 236.5 | — | … pendiente | — | RLM | — | ✅ W | +0.91 |
| 2026-10-30 | HOU @ DAL | ML | HOU ML | 62.2% | — | … pendiente | — | INFO | — | ❌ L | -1.00 |
| 2026-10-30 | HOU @ DAL | Spread | HOU -5.5 | -5.5 | — | … pendiente | — | INFO,STEAM | — | ❌ L | -1.00 |
| 2026-10-30 | HOU @ DAL | Total | Over 227.5 | 227.5 | — | … pendiente | — | GRADUAL,RLM,STEAM | — | ❌ L | -1.00 |
| 2026-10-30 | IND @ MIA | ML | MIA ML | 57.2% | — | … pendiente | — | GRADUAL,STEAM | — | ✅ W | +0.68 |
| 2026-10-30 | IND @ MIA | Spread | MIA -3.5 | -3.5 | — | … pendiente | — | INFO,RLM,STEAM | — | ✅ W | +0.91 |
| 2026-10-30 | IND @ MIA | Total | Under 241.5 | 241.5 | — | … pendiente | — | RLM,STEAM | — | ❌ L | -1.00 |
| 2026-10-30 | LAC @ MIN | ML | LAC ML | 25.9% | — | … pendiente | — | RLM | — | ❌ L | -1.00 |
| 2026-10-30 | LAC @ MIN | Spread | LAC +9.5 | +9.5 | — | … pendiente | — | RLM,STEAM | — | ❌ L | -1.00 |
| 2026-10-30 | LAC @ MIN | Total | Under 230.5 | 230.5 | — | … pendiente | — | RLM | — | ✅ W | +0.91 |
| 2026-10-30 | CHI @ BOS | ML | CHI ML | 14.8% | — | … pendiente | — | RLM | — | ❌ L | -1.00 |
| 2026-10-30 | CHI @ BOS | Spread | BOS -15.5 | -15.5 | — | … pendiente | — | STEAM | — | ❌ L | -1.00 |
| 2026-10-30 | CHI @ BOS | Total | Over 230.5 | 230.5 | — | … pendiente | — | RLM,STEAM | — | ✅ W | +0.91 |
| 2026-10-30 | DET @ BKN | ML | BKN ML | 25.2% | — | … pendiente | — | RLM,STEAM | — | ❌ L | -1.00 |
| 2026-10-30 | DET @ BKN | Spread | BKN +8.5 | +8.5 | — | … pendiente | — | STEAM | — | ❌ L | -1.00 |
| 2026-10-30 | DET @ BKN | Total | Under 227.5 | 227.5 | — | … pendiente | — | INFO,RLM | — | ✅ W | +0.91 |
| 2026-10-30 | NY @ PHI | ML | NY ML | 50.4% | — | … pendiente | — | RLM,STEAM | — | ❌ L | -1.00 |
| 2026-10-30 | NY @ PHI | Spread | NY -1.5 | -1.5 | — | … pendiente | — | INFO,RLM,STEAM | — | ❌ L | -1.00 |
| 2026-10-30 | NY @ PHI | Total | Under 230.5 | 230.5 | — | … pendiente | — | GRADUAL,INFO,RLM | — | ✅ W | +0.91 |
| 2026-10-30 | ORL @ TOR | ML | TOR ML | 60.9% | — | … pendiente | — | RLM | — | ❌ L | -1.00 |
| 2026-10-30 | ORL @ TOR | Spread | TOR -4.5 | -4.5 | — | … pendiente | — | RLM,STEAM | — | ❌ L | -1.00 |
| 2026-10-30 | ORL @ TOR | Total | Under 222.5 | 222.5 | — | … pendiente | — | RLM,STEAM | — | ❌ L | -1.00 |
| 2026-10-30 | CHA @ WSH | ML | CHA ML | 51.1% | — | … pendiente | — | GRADUAL | — | ❌ L | -1.00 |
| 2026-10-30 | CHA @ WSH | Spread | CHA -1.5 | -1.5 | — | … pendiente | — | INFO | — | ❌ L | -1.00 |
| 2026-10-30 | CHA @ WSH | Total | Under 223.5 | 223.5 | — | … pendiente | — | RLM,STEAM | — | ✅ W | +0.91 |
| 2026-10-29 | MEM @ POR | ML | POR ML | 71.4% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-10-29 | MEM @ POR | Spread | POR -7.5 | -7.5 | — | … pendiente | — | INFO,STEAM | — | ❌ L | -1.00 |
| 2026-10-29 | MEM @ POR | Total | Under 232.5 | 232.5 | — | … pendiente | — | RLM,STEAM | — | ✅ W | +0.95 |
| 2026-10-29 | CLE @ ATL | ML | ATL ML | 51.1% | — | … pendiente | — | RLM | — | ✅ W | +0.87 |
| 2026-10-29 | CLE @ ATL | Spread | ATL -1.5 | -1.5 | — | … pendiente | — | — | — | ✅ W | +0.95 |
| 2026-10-29 | CLE @ ATL | Total | Under 237.5 | 237.5 | — | … pendiente | — | — | — | ✅ W | +0.95 |
| 2026-10-29 | SAC @ NO | ML | SAC ML | 32.5% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-10-29 | SAC @ NO | Spread | NO -5.5 | -5.5 | — | … pendiente | — | INFO,STEAM | — | ✅ W | +0.85 |
| 2026-10-29 | SAC @ NO | Total | Under 236.5 | 236.5 | — | … pendiente | — | RLM | — | ❌ L | -1.00 |
| 2026-10-28 | LAL @ LAC | ML | LAL ML | 64.5% | — | … pendiente | — | INFO,RLM | — | ✅ W | +0.49 |
| 2026-10-28 | LAL @ LAC | Spread | LAL -5.5 | -5.5 | — | … pendiente | — | INFO,RLM,STEAM | — | ✅ W | +0.95 |
| 2026-10-28 | LAL @ LAC | Total | Under 228.5 | 228.5 | — | … pendiente | — | INFO,RLM | — | ✅ W | +0.87 |
| 2026-10-28 | OKC @ DAL | ML | OKC ML | 64.5% | — | … pendiente | — | RLM | — | ❌ L | -1.00 |
| 2026-10-28 | OKC @ DAL | Spread | OKC -5.5 | -5.5 | — | … pendiente | — | STEAM | — | ❌ L | -1.00 |
| 2026-10-28 | OKC @ DAL | Total | Under 230.5 | 230.5 | — | … pendiente | — | RLM | — | ✅ W | +0.91 |
| 2026-10-28 | SA @ UTAH | ML | UTAH ML | 18.3% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-10-28 | SA @ UTAH | Spread | UTAH +12.5 | +12.5 | — | … pendiente | — | INFO,STEAM | — | ✅ W | +0.91 |
| 2026-10-28 | SA @ UTAH | Total | Under 234.5 | 234.5 | — | … pendiente | — | RLM | — | ✅ W | +0.87 |
| 2026-10-28 | DEN @ NO | ML | NO ML | 37.8% | — | … pendiente | — | RLM | — | ❌ L | -1.00 |
| 2026-10-28 | DEN @ NO | Spread | NO +4.5 | +4.5 | — | … pendiente | — | STEAM | — | ❌ L | -1.00 |
| 2026-10-28 | DEN @ NO | Total | Under 238.5 | 238.5 | — | … pendiente | — | — | — | ✅ W | +0.95 |
| 2026-10-28 | GS @ MIN | ML | MIN ML | 58.3% | — | … pendiente | — | RLM | — | ❌ L | -1.00 |
| 2026-10-28 | GS @ MIN | Spread | MIN -3.5 | -3.5 | — | … pendiente | — | RLM,STEAM | — | ❌ L | -1.00 |
| 2026-10-28 | GS @ MIN | Total | Over 225.5 | 225.5 | — | … pendiente | — | INFO | — | ✅ W | +0.91 |
| 2026-10-28 | HOU @ MIL | ML | HOU ML | 72.6% | — | … pendiente | — | — | — | ✅ W | +0.32 |
| 2026-10-28 | HOU @ MIL | Spread | HOU -8.5 | -8.5 | — | … pendiente | — | — | — | ✅ W | +0.91 |
| 2026-10-28 | HOU @ MIL | Total | Over 227.5 | 227.5 | — | … pendiente | — | RLM,STEAM | — | ✅ W | +0.87 |
| 2026-10-28 | NY @ CHI | ML | NY ML | 70.0% | — | … pendiente | — | — | — | ✅ W | +0.37 |
| 2026-10-28 | NY @ CHI | Spread | NY -7.5 | -7.5 | — | … pendiente | — | INFO,RLM,STEAM | — | ❌ L | -1.00 |
| 2026-10-28 | NY @ CHI | Total | Under 234.5 | 234.5 | — | … pendiente | — | RLM,STEAM | — | ❌ L | -1.00 |
| 2026-10-28 | ORL @ TOR | ML | TOR ML | 60.9% | — | … pendiente | — | — | — | ✅ W | +0.57 |
| 2026-10-28 | ORL @ TOR | Spread | TOR -4.5 | -4.5 | — | … pendiente | — | STEAM | — | ✅ W | +0.91 |
| 2026-10-28 | ORL @ TOR | Total | Under 223.5 | 223.5 | — | … pendiente | — | RLM,STEAM | — | ❌ L | -1.00 |
| 2026-10-28 | CHA @ DET | ML | CHA ML | 28.6% | — | … pendiente | — | RLM | — | ❌ L | -1.00 |
| 2026-10-28 | CHA @ DET | Spread | CHA +7.5 | +7.5 | — | … pendiente | — | RLM,STEAM | — | ❌ L | -1.00 |
| 2026-10-28 | CHA @ DET | Total | Under 216.5 | 216.5 | — | … pendiente | — | RLM,STEAM | — | ✅ W | +0.87 |
| 2026-10-28 | MIA @ ATL | ML | ATL ML | 59.3% | — | … pendiente | — | GRADUAL,RLM | — | ❌ L | -1.00 |
| 2026-10-28 | MIA @ ATL | Spread | ATL -3.5 | -3.5 | — | … pendiente | — | STEAM | — | ❌ L | -1.00 |
| 2026-10-28 | MIA @ ATL | Total | Under 239.5 | 239.5 | — | … pendiente | — | GRADUAL | — | ❌ L | -1.00 |
| 2026-10-28 | PHI @ IND | ML | IND ML | 40.0% | — | … pendiente | — | GRADUAL,INFO | — | ❌ L | -1.00 |
| 2026-10-28 | PHI @ IND | Spread | IND +4.5 | +4.5 | — | … pendiente | — | INFO,STEAM | — | ❌ L | -1.00 |
| 2026-10-28 | PHI @ IND | Total | Under 237.5 | 237.5 | — | … pendiente | — | INFO,RLM | — | ✅ W | +0.91 |
| 2026-10-28 | WSH @ CLE | ML | WSH ML | 23.4% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-10-28 | WSH @ CLE | Spread | CLE -10.5 | -10.5 | — | … pendiente | — | STEAM | — | ❌ L | -1.00 |
| 2026-10-28 | WSH @ CLE | Total | Under 239.5 | 239.5 | — | … pendiente | — | — | — | ✅ W | +0.91 |
| 2026-10-27 | POR @ LAL | ML | LAL ML | 53.2% | — | … pendiente | — | RLM | — | ❌ L | -1.00 |
| 2026-10-27 | POR @ LAL | Spread | LAL -1.5 | -1.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-10-27 | POR @ LAL | Total | Under 233.5 | 233.5 | — | … pendiente | — | RLM | — | ❌ L | -1.00 |
| 2026-10-26 | GS @ DEN | ML | GS ML | 28.6% | — | … pendiente | — | — | — | ✅ W | +2.35 |
| 2026-10-26 | GS @ DEN | Spread | GS +7.5 | +7.5 | — | … pendiente | — | STEAM | — | ✅ W | +0.91 |
| 2026-10-26 | GS @ DEN | Total | Under 235.5 | 235.5 | — | … pendiente | — | RLM,STEAM | — | ❌ L | -1.00 |
| 2026-10-26 | MEM @ UTAH | ML | UTAH ML | 49.6% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-10-26 | MEM @ UTAH | Spread | UTAH +1.5 | +1.5 | — | … pendiente | — | INFO | — | ❌ L | -1.00 |
| 2026-10-26 | MEM @ UTAH | Total | Over 237.5 | 237.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-10-26 | ATL @ HOU | ML | ATL ML | 34.3% | — | … pendiente | — | RLM | — | ❌ L | -1.00 |
| 2026-10-26 | ATL @ HOU | Spread | ATL +5.5 | +5.5 | — | … pendiente | — | RLM,STEAM | — | ❌ L | -1.00 |
| 2026-10-26 | ATL @ HOU | Total | Under 229.5 | 229.5 | — | … pendiente | — | RLM | — | ❌ L | -1.00 |
| 2026-10-26 | IND @ MIL | ML | IND ML | 60.0% | — | … pendiente | — | GRADUAL,RLM | — | ❌ L | -1.00 |
| 2026-10-26 | IND @ MIL | Spread | IND -4.5 | -4.5 | — | … pendiente | — | INFO | — | ❌ L | -1.00 |
| 2026-10-26 | IND @ MIL | Total | Over 238.5 | 238.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-10-26 | PHX @ OKC | ML | OKC ML | 77.2% | — | … pendiente | — | INFO,RLM | — | ✅ W | +0.24 |
| 2026-10-26 | PHX @ OKC | Spread | OKC -10.5 | -10.5 | — | … pendiente | — | INFO,RLM | — | ✅ W | +0.91 |
| 2026-10-26 | PHX @ OKC | Total | Under 220.5 | 220.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-10-26 | CHI @ BOS | ML | CHI ML | 14.2% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-10-26 | CHI @ BOS | Spread | CHI +13.5 | +13.5 | — | … pendiente | — | RLM,STEAM | — | ❌ L | -1.00 |
| 2026-10-26 | CHI @ BOS | Total | Under 233.5 | 233.5 | — | … pendiente | — | RLM,STEAM | — | ✅ W | +0.91 |
| 2026-10-26 | DAL @ MIA | ML | DAL ML | 28.6% | — | … pendiente | — | GRADUAL | — | ✅ W | +2.35 |
| 2026-10-26 | DAL @ MIA | Spread | DAL +7.5 | +7.5 | — | … pendiente | — | INFO,RLM,STEAM | — | ✅ W | +0.91 |
| 2026-10-26 | DAL @ MIA | Total | Over 235.5 | 235.5 | — | … pendiente | — | GRADUAL | — | ❌ L | -1.00 |
| 2026-10-26 | MIN @ CLE | ML | MIN ML | 38.4% | — | … pendiente | — | GRADUAL,STEAM | — | ❌ L | -1.00 |
| 2026-10-26 | MIN @ CLE | Spread | MIN +4.5 | +4.5 | — | … pendiente | — | INFO,RLM,STEAM | — | ✅ W | +0.87 |
| 2026-10-26 | MIN @ CLE | Total | Under 233.5 | 233.5 | — | … pendiente | — | GRADUAL,RLM | — | ❌ L | -1.00 |
| 2026-10-26 | WSH @ CHA | ML | CHA ML | 56.3% | — | … pendiente | — | RLM | — | ✅ W | +0.70 |
| 2026-10-26 | WSH @ CHA | Spread | CHA -2.5 | -2.5 | — | … pendiente | — | INFO,STEAM | — | ✅ W | +0.87 |
| 2026-10-26 | WSH @ CHA | Total | Under 228.5 | 228.5 | — | … pendiente | — | RLM,STEAM | — | ✅ W | +0.91 |
| 2026-10-25 | MEM @ SAC | ML | SAC ML | 40.0% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-10-25 | MEM @ SAC | Spread | SAC +3.5 | +3.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-10-25 | MEM @ SAC | Total | Over 234.5 | 234.5 | — | … pendiente | — | — | — | ✅ W | +0.91 |
| 2026-10-25 | DET @ PHI | ML | DET ML | 49.6% | — | … pendiente | — | RLM | — | ✅ W | +0.93 |
| 2026-10-25 | DET @ PHI | Spread | DET -1.5 | -1.5 | — | … pendiente | — | INFO,STEAM | — | ✅ W | +0.98 |
| 2026-10-25 | DET @ PHI | Total | Under 227.5 | 227.5 | — | … pendiente | — | — | — | ✅ W | +0.95 |
| 2026-10-25 | LAC @ OKC | ML | LAC ML | 10.7% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-10-25 | LAC @ OKC | Spread | LAC +16.5 | +16.5 | — | … pendiente | — | STEAM | — | ✅ W | +0.87 |
| 2026-10-25 | LAC @ OKC | Total | Under 224.5 | 224.5 | — | … pendiente | — | — | — | ✅ W | +0.89 |
| 2026-10-25 | ORL @ NY | ML | NY ML | 71.8% | — | … pendiente | — | RLM | — | ❌ L | -1.00 |
| 2026-10-25 | ORL @ NY | Spread | NY -7.5 | -7.5 | — | … pendiente | — | INFO | — | ❌ L | -1.00 |
| 2026-10-25 | ORL @ NY | Total | Under 224.5 | 224.5 | — | … pendiente | — | — | — | ✅ W | +0.87 |
| 2026-10-25 | TOR @ MIN | ML | MIN ML | 51.1% | — | … pendiente | — | INFO | — | ✅ W | +0.87 |
| 2026-10-25 | TOR @ MIN | Spread | TOR +1.5 | +1.5 | — | … pendiente | — | INFO | — | ❌ L | -1.00 |
| 2026-10-25 | TOR @ MIN | Total | Under 229.5 | 229.5 | — | … pendiente | — | GRADUAL,RLM | — | ✅ W | +0.93 |
| 2026-10-25 | IND @ BKN | ML | BKN ML | 29.5% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-10-25 | IND @ BKN | Spread | BKN +7.5 | +7.5 | — | … pendiente | — | STEAM | — | ❌ L | -1.00 |
| 2026-10-25 | IND @ BKN | Total | Under 231.5 | 231.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-10-25 | LAL @ UTAH | ML | UTAH ML | 31.9% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-10-25 | LAL @ UTAH | Spread | LAL -6.5 | -6.5 | — | … pendiente | — | — | — | ✅ W | +0.93 |
| 2026-10-25 | LAL @ UTAH | Total | Under 237.5 | 237.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-10-24 | GS @ PHX | ML | GS ML | 24.3% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-10-24 | GS @ PHX | Spread | GS +9.5 | +9.5 | — | … pendiente | — | — | — | ✅ W | +0.89 |
| 2026-10-24 | GS @ PHX | Total | Over 221.5 | 221.5 | — | … pendiente | — | RLM | — | ✅ W | +0.87 |
| 2026-10-24 | NO @ DEN | ML | NO ML | 20.4% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-10-24 | NO @ DEN | Spread | NO +11.5 | +11.5 | — | … pendiente | — | — | — | ✅ W | +0.87 |
| 2026-10-24 | NO @ DEN | Total | Under 239.5 | 239.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-10-24 | HOU @ ATL | ML | ATL ML | 51.1% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-10-24 | HOU @ ATL | Spread | ATL -1.5 | -1.5 | — | … pendiente | — | INFO | — | ❌ L | -1.00 |
| 2026-10-24 | HOU @ ATL | Total | Under 227.5 | 227.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-10-24 | SA @ DAL | ML | DAL ML | 17.8% | — | … pendiente | — | INFO | — | ❌ L | -1.00 |
| 2026-10-24 | SA @ DAL | Spread | DAL +12.5 | +12.5 | — | … pendiente | — | INFO | — | ❌ L | -1.00 |
| 2026-10-24 | SA @ DAL | Total | Under 232.5 | 232.5 | — | … pendiente | — | GRADUAL | — | ✅ W | +0.89 |
| 2026-10-24 | WSH @ CHI | ML | CHI ML | 52.6% | — | … pendiente | — | GRADUAL,RLM | — | ❌ L | -1.00 |
| 2026-10-24 | WSH @ CHI | Spread | CHI -2.5 | -2.5 | — | … pendiente | — | STEAM | — | ❌ L | -1.00 |
| 2026-10-24 | WSH @ CHI | Total | Under 244.5 | 244.5 | — | … pendiente | — | — | — | ✅ W | +0.87 |
| 2026-10-24 | BKN @ CLE | ML | BKN ML | 20.0% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-10-24 | BKN @ CLE | Spread | BKN +11.5 | +11.5 | — | … pendiente | — | — | — | ✅ W | +0.89 |
| 2026-10-24 | BKN @ CLE | Total | Under 228.5 | 228.5 | — | … pendiente | — | RLM | — | ❌ L | -1.00 |
| 2026-10-24 | MIL @ PHI | ML | MIL ML | 16.3% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-10-24 | MIL @ PHI | Spread | MIL +12.5 | +12.5 | — | … pendiente | — | RLM,STEAM | — | ✅ W | +0.91 |
| 2026-10-24 | MIL @ PHI | Total | Under 235.5 | 235.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-10-24 | MIA @ CHA | ML | CHA ML | 43.7% | — | … pendiente | — | GRADUAL | — | ✅ W | +1.20 |
| 2026-10-24 | MIA @ CHA | Spread | CHA +3.5 | +3.5 | — | … pendiente | — | STEAM | — | ✅ W | +0.87 |
| 2026-10-24 | MIA @ CHA | Total | Under 229.5 | 229.5 | — | … pendiente | — | GRADUAL,RLM | — | ✅ W | +0.89 |
| 2026-10-23 | LAC @ LAL | ML | LAC ML | 23.4% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-10-23 | LAC @ LAL | Spread | LAC +9.5 | +9.5 | — | … pendiente | — | RLM | — | ✅ W | +0.89 |
| 2026-10-23 | LAC @ LAL | Total | Under 228.5 | 228.5 | — | … pendiente | — | RLM | — | ❌ L | -1.00 |
| 2026-10-23 | MEM @ GS | ML | GS ML | 58.3% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-10-23 | MEM @ GS | Spread | GS -3.5 | -3.5 | — | … pendiente | — | STEAM | — | ❌ L | -1.00 |
| 2026-10-23 | MEM @ GS | Total | Under 235.5 | 235.5 | — | … pendiente | — | — | — | ✅ W | +0.91 |
| 2026-10-23 | POR @ SAC | ML | POR ML | 72.2% | — | … pendiente | — | — | — | ✅ W | +0.33 |
| 2026-10-23 | POR @ SAC | Spread | POR -7.5 | -7.5 | — | … pendiente | — | — | — | ✅ W | +0.91 |
| 2026-10-23 | POR @ SAC | Total | Under 232.5 | 232.5 | — | … pendiente | — | RLM | — | ❌ L | -1.00 |
| 2026-10-23 | HOU @ SA | ML | HOU ML | 30.0% | — | … pendiente | — | GRADUAL,RLM | — | ✅ W | +2.20 |
| 2026-10-23 | HOU @ SA | Spread | HOU +6.5 | +6.5 | — | … pendiente | — | — | — | ✅ W | +0.95 |
| 2026-10-23 | HOU @ SA | Total | Under 225.5 | 225.5 | — | … pendiente | — | RLM | — | ✅ W | +0.91 |
| 2026-10-23 | NO @ UTAH | ML | NO ML | 44.9% | — | … pendiente | — | RLM | — | ❌ L | -1.00 |
| 2026-10-23 | NO @ UTAH | Spread | NO +2.5 | +2.5 | — | … pendiente | — | — | — | ✅ W | +0.93 |
| 2026-10-23 | NO @ UTAH | Total | Under 238.5 | 238.5 | — | … pendiente | — | RLM | — | ❌ L | -1.00 |
| 2026-10-23 | DET @ MIA | ML | DET ML | 46.8% | — | … pendiente | — | GRADUAL,RLM | — | ✅ W | +1.05 |
| 2026-10-23 | DET @ MIA | Spread | DET +1.5 | +1.5 | — | … pendiente | — | STEAM | — | ✅ W | +0.95 |
| 2026-10-23 | DET @ MIA | Total | Under 234.5 | 234.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-10-23 | ATL @ CHA | ML | CHA ML | 43.7% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-10-23 | ATL @ CHA | Spread | CHA +2.5 | +2.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-10-23 | ATL @ CHA | Total | Over 225.5 | 225.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-10-23 | DAL @ IND | ML | DAL ML | 33.6% | — | … pendiente | — | GRADUAL | — | ✅ W | +1.85 |
| 2026-10-23 | DAL @ IND | Spread | IND -5.5 | -5.5 | — | … pendiente | — | STEAM | — | ❌ L | -1.00 |
| 2026-10-23 | DAL @ IND | Total | Over 236.5 | 236.5 | — | … pendiente | — | GRADUAL | — | ❌ L | -1.00 |
| 2026-10-23 | MIN @ ORL | ML | ORL ML | 46.8% | — | … pendiente | — | RLM | — | ❌ L | -1.00 |
| 2026-10-23 | MIN @ ORL | Spread | ORL +1.5 | +1.5 | — | … pendiente | — | RLM | — | ❌ L | -1.00 |
| 2026-10-23 | MIN @ ORL | Total | Under 236.5 | 236.5 | — | … pendiente | — | GRADUAL,RLM | — | ✅ W | +0.91 |
| 2026-10-23 | NY @ BOS | ML | BOS ML | 55.1% | — | … pendiente | — | — | — | ✅ W | +0.74 |
| 2026-10-23 | NY @ BOS | Spread | BOS -2.5 | -2.5 | — | … pendiente | — | — | — | ✅ W | +0.91 |
| 2026-10-23 | NY @ BOS | Total | Under 223.5 | 223.5 | — | … pendiente | — | GRADUAL,RLM | — | ✅ W | +0.91 |
| 2026-10-23 | TOR @ WSH | ML | TOR ML | 65.7% | — | … pendiente | — | GRADUAL | — | ✅ W | +0.46 |
| 2026-10-23 | TOR @ WSH | Spread | TOR -5.5 | -5.5 | — | … pendiente | — | STEAM | — | ✅ W | +0.95 |
| 2026-10-23 | TOR @ WSH | Total | Under 236.5 | 236.5 | — | … pendiente | — | — | — | ✅ W | +0.89 |
| 2026-10-23 | CHI @ MIL | ML | MIL ML | 51.1% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-10-23 | CHI @ MIL | Spread | MIL -1.5 | -1.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-10-23 | CHI @ MIL | Total | Under 237.5 | 237.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-10-22 | DEN @ OKC | ML | DEN ML | 27.4% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-10-22 | DEN @ OKC | Spread | DEN +7.5 | +7.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-10-22 | DEN @ OKC | Total | Under 235.5 | 235.5 | — | … pendiente | — | — | — | ✅ W | +0.91 |
| 2026-10-22 | CLE @ PHI | ML | CLE ML | 41.7% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-10-22 | CLE @ PHI | Spread | CLE +3.5 | +3.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-10-22 | CLE @ PHI | Total | Under 235.5 | 235.5 | — | … pendiente | — | — | — | ✅ W | +0.93 |
| 2026-10-21 | SAC @ LAC | ML | LAC ML | 60.9% | — | … pendiente | — | — | — | ✅ W | +0.57 |
| 2026-10-21 | SAC @ LAC | Spread | LAC -4.5 | -4.5 | — | … pendiente | — | — | — | ✅ W | +0.91 |
| 2026-10-21 | SAC @ LAC | Total | Over 229.5 | 229.5 | — | … pendiente | — | RLM | — | ❌ L | -1.00 |
| 2026-10-21 | PHX @ POR | ML | PHX ML | 40.0% | — | … pendiente | — | RLM | — | ❌ L | -1.00 |
| 2026-10-21 | PHX @ POR | Spread | PHX +4.5 | +4.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-10-21 | PHX @ POR | Total | Under 235.5 | 235.5 | — | … pendiente | — | RLM | — | ✅ W | +0.91 |
| 2026-10-21 | GS @ LAL | ML | LAL ML | 70.5% | — | … pendiente | — | RLM | — | ✅ W | +0.36 |
| 2026-10-21 | GS @ LAL | Spread | LAL -7.5 | -7.5 | — | … pendiente | — | — | — | ✅ W | +0.95 |
| 2026-10-21 | GS @ LAL | Total | Over 230.5 | 230.5 | — | … pendiente | — | — | — | ✅ W | +0.91 |
| 2026-10-21 | DAL @ HOU | ML | DAL ML | 26.6% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-10-21 | DAL @ HOU | Spread | HOU -8.5 | -8.5 | — | … pendiente | — | RLM | — | ✅ W | +0.98 |
| 2026-10-21 | DAL @ HOU | Total | Over 229.5 | 229.5 | — | … pendiente | — | — | — | ✅ W | +0.87 |
| 2026-10-21 | IND @ NO | ML | NO ML | 41.7% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-10-21 | IND @ NO | Spread | NO +3.5 | +3.5 | — | … pendiente | — | — | — | ✅ W | +0.91 |
| 2026-10-21 | IND @ NO | Total | Over 241.5 | 241.5 | — | … pendiente | — | — | — | ✅ W | +0.95 |
| 2026-10-21 | UTAH @ MEM | ML | UTAH ML | 50.4% | — | … pendiente | — | RLM | — | ❌ L | -1.00 |
| 2026-10-21 | UTAH @ MEM | Spread | MEM +1.5 | +1.5 | — | … pendiente | — | RLM | — | ✅ W | +0.87 |
| 2026-10-21 | UTAH @ MEM | Total | Under 242.5 | 242.5 | — | … pendiente | — | — | — | ✅ W | +0.87 |
| 2026-10-21 | CHI @ TOR | ML | TOR ML | 76.6% | — | … pendiente | — | — | — | ✅ W | +0.25 |
| 2026-10-21 | CHI @ TOR | Spread | TOR -9.5 | -9.5 | — | … pendiente | — | — | — | ✅ W | +0.93 |
| 2026-10-21 | CHI @ TOR | Total | Under 236.5 | 236.5 | — | … pendiente | — | — | — | ✅ W | +0.89 |
| 2026-10-21 | MIN @ MIA | ML | MIN ML | 48.3% | — | … pendiente | — | — | — | ✅ W | +0.98 |
| 2026-10-21 | MIN @ MIA | Spread | MIN +1.5 | +1.5 | — | … pendiente | — | — | — | ✅ W | +0.89 |
| 2026-10-21 | MIN @ MIA | Total | Under 242.5 | 242.5 | — | … pendiente | — | — | — | ✅ W | +0.93 |
| 2026-10-21 | CHA @ BKN | ML | CHA ML | 51.1% | — | … pendiente | — | RLM | — | ✅ W | +0.87 |
| 2026-10-21 | CHA @ BKN | Spread | CHA -1.5 | -1.5 | — | … pendiente | — | — | — | ✅ W | +0.98 |
| 2026-10-21 | CHA @ BKN | Total | Over 220.5 | 220.5 | — | … pendiente | — | RLM | — | ❌ L | -1.00 |
| 2026-10-21 | ATL @ ORL | ML | ATL ML | 43.7% | — | … pendiente | — | RLM | — | ✅ W | +1.20 |
| 2026-10-21 | ATL @ ORL | Spread | ATL +2.5 | +2.5 | — | … pendiente | — | — | — | ✅ W | +0.95 |
| 2026-10-21 | ATL @ ORL | Total | Under 235.5 | 235.5 | — | … pendiente | — | GRADUAL,RLM | — | ❌ L | -1.00 |
| 2026-10-21 | MIL @ WSH | ML | MIL ML | 36.3% | — | … pendiente | — | RLM | — | ❌ L | -1.00 |
| 2026-10-21 | MIL @ WSH | Spread | MIL +5.5 | +5.5 | — | … pendiente | — | RLM | — | ❌ L | -1.00 |
| 2026-10-21 | MIL @ WSH | Total | Over 238.5 | 238.5 | — | … pendiente | — | — | — | ✅ W | +0.95 |
| 2026-10-20 | OKC @ SA | ML | SA ML | 56.3% | — | … pendiente | — | GRADUAL,RLM | — | ❌ L | -1.00 |
| 2026-10-20 | OKC @ SA | Spread | SA -2.5 | -2.5 | — | … pendiente | — | RLM | — | ❌ L | -1.00 |
| 2026-10-20 | OKC @ SA | Total | Under 231.5 | 231.5 | — | … pendiente | — | RLM | — | ✅ W | +0.93 |
| 2026-10-20 | PHI @ NY | ML | NY ML | 63.1% | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-10-20 | PHI @ NY | Spread | NY -4.5 | -4.5 | — | … pendiente | — | — | — | ❌ L | -1.00 |
| 2026-10-20 | PHI @ NY | Total | Under 231.5 | 231.5 | — | … pendiente | — | — | — | ✅ W | +0.91 |
| 2026-10-20 | BOS @ DET | ML | BOS ML | 50.4% | — | … pendiente | — | RLM | — | ❌ L | -1.00 |
| 2026-10-20 | BOS @ DET | Spread | DET +1.5 | +1.5 | — | … pendiente | — | — | — | ✅ W | +0.85 |
| 2026-10-20 | BOS @ DET | Total | Over 222.5 | 222.5 | — | … pendiente | — | GRADUAL,RLM | — | ✅ W | +0.95 |
