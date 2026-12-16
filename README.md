![Automated Trading Engine — editorial cover](docs/portfolio/cover.svg)

# Automated Trading Engine

**Risk controls before execution.**

## Research objective
Explore a browser-based trading dashboard with a separate execution and risk layer. Paper trading is the intended default; live execution is not established by this repository.

## Proposed architecture
| Layer | Responsibility |
|---|---|
| Chrome extension | Display market state, account mode and controls |
| Python service | Normalize data and coordinate strategy evaluation |
| Market adapter | Obtain quotes and timestamps from a supported provider |
| Risk gate | Reject stale data and enforce exposure limits |
| Paper execution | Simulate orders, fills and account changes |
| Audit log | Record decisions, rejections and simulated results |

## Risk management
The design requires fresh market data, valid instrument metadata, explicit position sizing, exposure limits and a stop mechanism. Missing or stale quotes should block execution rather than trigger fallback orders. A previous development session encountered stale MT5 market data; this is a known integration concern.

## Simulation quality
Paper fills should account for spreads, fees and slippage assumptions. Historical evaluation should avoid look-ahead bias and separate training from evaluation periods. A simulated result is not proof of future profitability.

## Security and operational boundaries
Credentials must remain outside version control. Live mode, if implemented later, should require explicit authorization and independent safeguards. No broker credentials belong in this public repository.

## Recovery status
Original source is unavailable. No live execution, verified returns or newly tested strategy is claimed. This repository is a research specification, not investment advice.

---

Project by Chaital Srivastava. Cover is editorial concept artwork, not an application screenshot.
