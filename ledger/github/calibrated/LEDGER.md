# Ledger de picks — proyección calibrada (workflow de GitHub)
_Actualizado: 2027-01-02 18:07 UTC · un pick por partido y mercado (primer snapshot del modelo, con la línea de DraftKings del NBA Odds Tracker (o de ESPN si el partido no está en el tracker) en ese momento)._

Generado por el workflow *Ejecutar modelo* con la proyección calibrada hacia el mercado, la misma de las tablas de la corrida. Incluye todos los partidos, no sólo los picks recomendados. Proyección cruda: [../LEDGER.md](../LEDGER.md)

**Mercado vs modelo:** ▲ *a favor* = la línea de cierre se movió hacia el número del modelo (CLV positivo); ▼ *en contra* = se alejó; umbral 0.25 pts en spread/total y 0.5 pp de probabilidad en ML. CLV en puntos (spread/total) o en pp de probabilidad sin vig (ML). Spread y total se califican contra la línea del pick a −110; ML al precio del pick.

## Récord

| Grupo | Valor | Picks | Calificados | Récord | WR | Unidades | ROI | CLV medio |
|---|---|---|---|---|---|---|---|---|
| GENERAL | todos | 156 | 156 | 74-82-0 | 47.4% | +4.09 | +2.6% | -0.021 |
| mercado | ml | 52 | 52 | 19-33-0 | 36.5% | +2.99 | +5.8% | +0.003 |
| mercado | spread | 52 | 52 | 27-25-0 | 51.9% | -0.44 | -0.9% | -0.071 |
| mercado | total | 52 | 52 | 28-24-0 | 53.8% | +1.54 | +3.0% | +0.000 |
| movimiento | a favor | 36 | 36 | 16-20-0 | 44.4% | -5.61 | -15.6% | +1.040 |
| movimiento | en contra | 32 | 32 | 18-14-0 | 56.2% | +9.18 | +28.7% | -1.229 |
| movimiento | pendiente | 66 | 66 | 28-38-0 | 42.4% | -0.74 | -1.1% | — |
| movimiento | sin movimiento | 22 | 22 | 12-10-0 | 54.5% | +1.26 | +5.7% | -0.000 |
| mercado × movimiento | ml · a favor | 15 | 15 | 5-10-0 | 33.3% | -5.56 | -37.0% | +0.029 |
| mercado × movimiento | ml · en contra | 11 | 11 | 4-7-0 | 36.4% | +3.42 | +31.1% | -0.031 |
| mercado × movimiento | ml · pendiente | 22 | 22 | 9-13-0 | 40.9% | +6.98 | +31.7% | — |
| mercado × movimiento | ml · sin movimiento | 4 | 4 | 1-3-0 | 25.0% | -1.86 | -46.5% | -0.001 |
| mercado × movimiento | spread · a favor | 8 | 8 | 4-4-0 | 50.0% | -0.41 | -5.1% | +1.875 |
| mercado × movimiento | spread · en contra | 8 | 8 | 4-4-0 | 50.0% | -0.32 | -4.0% | -2.125 |
| mercado × movimiento | spread · pendiente | 24 | 24 | 11-13-0 | 45.8% | -3.12 | -13.0% | — |
| mercado × movimiento | spread · sin movimiento | 12 | 12 | 8-4-0 | 66.7% | +3.41 | +28.4% | +0.000 |
| mercado × movimiento | total · a favor | 13 | 13 | 7-6-0 | 53.8% | +0.36 | +2.8% | +1.692 |
| mercado × movimiento | total · en contra | 13 | 13 | 10-3-0 | 76.9% | +6.08 | +46.7% | -1.692 |
| mercado × movimiento | total · pendiente | 20 | 20 | 8-12-0 | 40.0% | -4.61 | -23.0% | — |
| mercado × movimiento | total · sin movimiento | 6 | 6 | 3-3-0 | 50.0% | -0.29 | -4.8% | +0.000 |

## CLV y movimiento del mercado hacia el modelo

_% hacia el modelo = picks en que la línea se movió a favor ÷ picks con movimiento (sin contar "sin movimiento"); 50% es lo esperado por azar y `p (azar)` es la probabilidad de ver ese % o más si la línea se moviera al azar. CLV medio por pick con cierre conocido, con su intervalo de confianza del 95%: si el intervalo no incluye 0, el CLV es distinguible del azar._

| Mercado | Con cierre | ▲ a favor | ▼ en contra | % hacia el modelo | p (azar) | CLV medio | IC 95% |
|---|---|---|---|---|---|---|---|
| Spread | 28 | 8 | 8 | 50.0% | 0.598 | -0.07 pts | [-0.80, +0.66] |
| Total | 32 | 13 | 13 | 50.0% | 0.577 | +0.00 pts | [-0.64, +0.64] |
| ML | 30 | 15 | 11 | 57.7% | 0.279 | +0.32 pp | [-1.20, +1.84] |
| **Todos** | 90 | 36 | 32 | 52.9% | 0.358 | — | — |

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
| 2027-01-01 | PHI @ MIL | Spread | PHI -12.5 | -12.5 | — | … pendiente | — | — | 71 | ❌ L | -1.00 |
| 2027-01-01 | PHI @ MIL | Total | Under 229.5 | 229.5 | — | … pendiente | — | — | 33 | ✅ W | +0.93 |
| 2027-01-01 | LAC @ TOR | ML | LAC ML | 23.9% | — | … pendiente | — | — | 9 | ❌ L | -1.00 |
| 2027-01-01 | LAC @ TOR | Spread | LAC +9.5 | +9.5 | — | … pendiente | — | — | 44 | ❌ L | -1.00 |
| 2027-01-01 | LAC @ TOR | Total | Over 217.5 | 217.5 | — | … pendiente | — | — | 76 | ✅ W | +0.88 |
| 2027-01-01 | ORL @ DET | ML | ORL ML | 30.8% | — | … pendiente | — | — | 13 | ❌ L | -1.00 |
| 2027-01-01 | ORL @ DET | Spread | ORL +6.5 | +6.5 | — | … pendiente | — | — | 39 | ❌ L | -1.00 |
| 2027-01-01 | ORL @ DET | Total | Under 213.5 | 213.5 | — | … pendiente | — | — | 19 | ❌ L | -1.00 |
| 2027-01-01 | SA @ WSH | ML | WSH ML | 19.1% | — | … pendiente | — | — | 4 | ❌ L | -1.00 |
| 2027-01-01 | SA @ WSH | Spread | WSH +12.5 | +12.5 | — | … pendiente | — | — | 21 | ❌ L | -1.00 |
| 2027-01-01 | SA @ WSH | Total | Under 216.5 | 216.5 | — | … pendiente | — | — | 14 | ❌ L | -1.00 |
| 2026-12-31 | NY @ PHX | ML | PHX ML | 44.9% | 54.3% | ▲ a favor | +9.42 | RLM | 35 | ✅ W | +1.14 |
| 2026-12-31 | NY @ PHX | Spread | PHX +2.5 | +2.5 | -1.5 | ▲ a favor | +4.00 | — | 46 | ✅ W | +0.89 |
| 2026-12-31 | NY @ PHX | Total | Over 213.5 | 213.5 | 211.5 | ▼ en contra | -2.00 | — | 82 | ✅ W | +0.90 |
| 2026-12-31 | LAL @ NO | ML | NO ML | 19.0% | 19.3% | = sin mov. | +0.31 | RLM | 3 | ❌ L | -1.00 |
| 2026-12-31 | LAL @ NO | Spread | NO +10.5 | +10.5 | +10.5 | = sin mov. | +0.00 | OFF_MARKET | 26 | ✅ W | +0.91 |
| 2026-12-31 | LAL @ NO | Total | Under 226.5 | 226.5 | 226.5 | = sin mov. | -0.00 | RLM | 32 | ❌ L | -1.00 |
| 2026-12-31 | MIA @ OKC | ML | MIA ML | 45.7% | — | … pendiente | — | — | 31 | ❌ L | -1.00 |
| 2026-12-31 | MIA @ OKC | Spread | MIA +2.5 | +2.5 | — | … pendiente | — | — | 42 | ❌ L | -1.00 |
| 2026-12-31 | MIA @ OKC | Total | Over 227.5 | 227.5 | 226.5 | ▼ en contra | -1.00 | RLM | 69 | ❌ L | -1.00 |
| 2026-12-31 | BKN @ SAC | ML | SAC ML | 36.3% | — | … pendiente | — | — | 11 | ❌ L | -1.00 |
| 2026-12-31 | BKN @ SAC | Spread | SAC +4.5 | +4.5 | — | … pendiente | — | — | 25 | ❌ L | -1.00 |
| 2026-12-31 | BKN @ SAC | Total | Under 224.5 | 224.5 | — | … pendiente | — | — | 46 | ❌ L | -1.00 |
| 2026-12-28 | MIN @ DEN | ML | DEN ML | 63.5% | 68.6% | ▲ a favor | +5.09 | — | 83 | ❌ L | -1.00 |
| 2026-12-28 | MIN @ DEN | Spread | DEN -4.5 | -4.5 | -6.5 | ▲ a favor | +2.00 | OFF_MARKET | 68 | ❌ L | -1.00 |
| 2026-12-28 | MIN @ DEN | Total | Under 229.5 | 229.5 | 230.5 | ▼ en contra | -1.00 | — | 46 | ✅ W | +0.91 |
| 2026-12-28 | GS @ PHX | ML | GS ML | 23.2% | 24.3% | ▲ a favor | +1.06 | — | 23 | ❌ L | -1.00 |
| 2026-12-28 | GS @ PHX | Spread | GS +9.5 | +9.5 | +9.5 | = sin mov. | -0.00 | OFF_MARKET | 47 | ✅ W | +0.96 |
| 2026-12-28 | GS @ PHX | Total | Over 218.5 | 218.5 | 219.5 | ▲ a favor | +1.00 | OFF_MARKET | 61 | ❌ L | -1.00 |
| 2026-12-28 | CLE @ BOS | ML | CLE ML | 23.4% | 22.9% | = sin mov. | -0.44 | — | 11 | ❌ L | -1.00 |
| 2026-12-28 | CLE @ BOS | Spread | CLE +10.5 | +10.5 | +10.5 | = sin mov. | -0.00 | — | 47 | ❌ L | -1.00 |
| 2026-12-28 | CLE @ BOS | Total | Over 222.5 | 222.5 | 221.5 | ▼ en contra | -1.00 | RLM | 65 | ✅ W | +0.90 |
| 2026-12-28 | NO @ TOR | ML | NO ML | 37.7% | 39.2% | ▲ a favor | +1.47 | RLM | 16 | ❌ L | -1.00 |
| 2026-12-28 | NO @ TOR | Spread | NO +4.5 | +4.5 | +4.5 | = sin mov. | -0.00 | RLM | 40 | ❌ L | -1.00 |
| 2026-12-28 | NO @ TOR | Total | Under 223.5 | 223.5 | 222.5 | ▲ a favor | +1.00 | — | 44 | ✅ W | +0.92 |
| 2026-12-27 | MEM @ LAL | ML | LAL ML | 54.5% | 53.2% | ▼ en contra | -1.32 | RLM | 79 | ✅ W | +0.76 |
| 2026-12-27 | MEM @ LAL | Spread | LAL -2.5 | -2.5 | -1.5 | ▼ en contra | -1.00 | OFF_MARKET | 40 | ✅ W | +0.92 |
| 2026-12-27 | MEM @ LAL | Total | Over 221.5 | 221.5 | 223.5 | ▲ a favor | +2.00 | GRADUAL | 68 | ❌ L | -1.00 |
| 2026-12-27 | PHI @ LAC | ML | LAC ML | 23.4% | 20.4% | ▼ en contra | -2.93 | — | 4 | ❌ L | -1.00 |
| 2026-12-27 | PHI @ LAC | Spread | PHI -9.5 | -9.5 | -11.5 | ▲ a favor | +2.00 | OFF_MARKET | 68 | ❌ L | -1.00 |
| 2026-12-27 | PHI @ LAC | Total | Over 220.5 | 220.5 | 220.5 | = sin mov. | +0.00 | — | 71 | ✅ W | +0.91 |
| 2026-12-27 | MIN @ GS | ML | GS ML | 47.9% | 51.0% | ▲ a favor | +3.07 | GRADUAL | 47 | ✅ W | +1.00 |
| 2026-12-27 | MIN @ GS | Spread | GS +1.5 | +1.5 | -1.5 | ▲ a favor | +3.00 | OFF_MARKET | 58 | ✅ W | +0.90 |
| 2026-12-27 | MIN @ GS | Total | Under 228.5 | 228.5 | 229.5 | ▼ en contra | -1.00 | — | 36 | ✅ W | +0.91 |
| 2026-12-27 | IND @ DEN | ML | IND ML | 21.7% | 19.4% | ▼ en contra | -2.36 | GRADUAL | 7 | ❌ L | -1.00 |
| 2026-12-27 | IND @ DEN | Spread | IND +10.5 | +10.5 | +11.5 | ▼ en contra | -1.00 | OFF_MARKET | 51 | ❌ L | -1.00 |
| 2026-12-27 | IND @ DEN | Total | Over 232.5 | 232.5 | 231.5 | ▼ en contra | -1.00 | — | 51 | ❌ L | -1.00 |
| 2026-12-27 | ATL @ SA | ML | ATL ML | 33.3% | 40.0% | ▲ a favor | +6.69 | RLM | 8 | ❌ L | -1.00 |
| 2026-12-27 | ATL @ SA | Spread | SA -5.5 | -5.5 | -3.5 | ▼ en contra | -2.00 | RLM | 60 | ✅ W | +0.91 |
| 2026-12-27 | ATL @ SA | Total | Under 221.5 | 221.5 | 218.5 | ▲ a favor | +3.00 | — | 35 | ❌ L | -1.00 |
| 2026-12-27 | POR @ DET | ML | POR ML | 45.1% | 46.8% | ▲ a favor | +1.79 | RLM | 28 | ❌ L | -1.00 |
| 2026-12-27 | POR @ DET | Spread | POR +2.5 | +2.5 | +1.5 | ▲ a favor | +1.00 | RLM | 39 | ❌ L | -1.00 |
| 2026-12-27 | POR @ DET | Total | Over 218.5 | 218.5 | — | … pendiente | — | — | 62 | ❌ L | -1.00 |
| 2026-12-27 | BKN @ NY | ML | BKN ML | 19.4% | 22.2% | ▲ a favor | +2.83 | — | 8 | ❌ L | -1.00 |
| 2026-12-27 | BKN @ NY | Spread | BKN +11.5 | +11.5 | +10.5 | ▲ a favor | +1.00 | — | 57 | ✅ W | +0.93 |
| 2026-12-27 | BKN @ NY | Total | Under 212.5 | 212.5 | 212.5 | = sin mov. | -0.00 | — | 34 | ❌ L | -1.00 |
| 2026-12-27 | CHA @ MIA | ML | CHA ML | 23.4% | 22.8% | ▼ en contra | -0.60 | — | 9 | ✅ W | +3.10 |
| 2026-12-27 | CHA @ MIA | Spread | CHA +9.5 | +9.5 | +10.5 | ▼ en contra | -1.00 | — | 53 | ✅ W | +0.91 |
| 2026-12-27 | CHA @ MIA | Total | Over 218.5 | 218.5 | 216.5 | ▼ en contra | -2.00 | RLM | 67 | ✅ W | +0.88 |
| 2026-12-27 | MIL @ ORL | ML | MIL ML | 26.9% | 26.5% | = sin mov. | -0.37 | — | 5 | ❌ L | -1.00 |
| 2026-12-27 | MIL @ ORL | Spread | MIL +8.5 | +8.5 | +8.5 | = sin mov. | -0.00 | — | 26 | ❌ L | -1.00 |
| 2026-12-27 | MIL @ ORL | Total | Under 220.5 | 220.5 | 221.5 | ▼ en contra | -1.00 | — | 42 | ✅ W | +0.93 |
| 2026-12-27 | UTAH @ SAC | ML | SAC ML | 43.7% | 42.9% | ▼ en contra | -0.79 | — | 20 | ❌ L | -1.00 |
| 2026-12-27 | UTAH @ SAC | Spread | SAC +2.5 | +2.5 | — | … pendiente | — | — | 25 | ❌ L | -1.00 |
| 2026-12-27 | UTAH @ SAC | Total | Under 236.5 | 236.5 | 234.5 | ▲ a favor | +2.00 | — | 59 | ❌ L | -1.00 |
| 2026-12-27 | WSH @ CLE | ML | WSH ML | 20.1% | 23.3% | ▲ a favor | +3.16 | RLM | 9 | ❌ L | -1.00 |
| 2026-12-27 | WSH @ CLE | Spread | CLE -11.5 | -11.5 | -10.5 | ▼ en contra | -1.00 | — | 43 | ✅ W | +0.94 |
| 2026-12-27 | WSH @ CLE | Total | Under 228.5 | 228.5 | 227.5 | ▲ a favor | +1.00 | — | 37 | ✅ W | +0.94 |
| 2026-12-27 | OKC @ HOU | ML | OKC ML | 10.8% | — | … pendiente | — | — | 14 | ✅ W | +7.90 |
| 2026-12-27 | OKC @ HOU | Spread | OKC +17.5 | +17.5 | — | … pendiente | — | — | 54 | ✅ W | +0.88 |
| 2026-12-27 | OKC @ HOU | Total | Over 219.5 | 219.5 | — | … pendiente | — | — | 78 | ✅ W | +0.93 |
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
