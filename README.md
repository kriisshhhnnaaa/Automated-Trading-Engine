# Automated Trading Engine

![Project banner](docs/portfolio/banner.svg)

**A risk-first architecture for browser-based algorithmic trading research and paper execution.**

> **Project status:** Recovered design specification. The original application source is unavailable. This repository is not a working trading service, and no returns, broker connections or live execution capabilities are verified.

## Overview

Automated Trading Engine explores the design of a compact trading terminal that brings market observation, strategy evaluation, simulated execution and account monitoring into a single browser interface. The original concept focused on a Chrome extension that could sit alongside a market chart, providing an operator with a clear view of what the engine was analysing, why a potential order was being considered and whether the account could safely accommodate it.

The central engineering principle is that execution must never be treated as an automatic consequence of a signal. Market information can be incomplete, strategies can produce contradictory results and account conditions can change between analysis and execution. A separate risk layer is therefore responsible for approving or rejecting each proposed order. Paper trading is the intended default environment for exploring these interactions without committing real capital.

## Product goals

The project aims to make automated decisions understandable rather than presenting a mysterious trading robot. An operator should be able to inspect the selected instrument, data freshness, strategy configuration, account state and decision history without switching between several applications. The interface should distinguish observations from proposed actions and proposed actions from completed orders.

The design also separates experimentation from operational execution. A historical backtest, a simulated account and a real broker account have different assumptions and failure modes. Results from one environment should not silently carry over into another. A future implementation should identify the active environment in every relevant view, event and order record.

## System architecture

![Proposed workflow](docs/portfolio/workflow.svg)

| Component | Proposed responsibility |
| --- | --- |
| Browser extension | Operator controls, status and account visualisation |
| Python service | Market data processing and strategy orchestration |
| Market adapter | Provider-specific quote and instrument normalization |
| Strategy module | Generate candidate decisions from validated inputs |
| Risk gate | Enforce account, exposure and data quality constraints |
| Paper execution | Simulate order lifecycle and account changes |
| Audit storage | Record decisions, errors and configuration versions |

The browser interface should remain independent of broker-specific implementation details. A backend service can translate provider responses into consistent internal records, allowing strategy logic to consume the same representation regardless of the source. This boundary also simplifies testing because a deterministic fixture can replace a network connection.

A normalized quote should carry an instrument identifier, bid, ask, timestamp and source. Instrument metadata should describe permitted quantity increments, currency, contract size and trading availability. The strategy layer should receive validated records rather than raw provider responses. An order proposal should retain the identifier of the market observation that produced it, making later investigation possible.

## Dashboard experience

The proposed dashboard uses a dark terminal-inspired visual language with compact information panels and restrained colour. The main status area communicates whether the engine is stopped, analysing, waiting for data or processing an approved paper order. A separate mode indicator distinguishes simulated operation from any future live environment.

Market analysis panels should expose the observations behind a candidate signal, including the selected time interval and relevant indicator values. Account panels should distinguish balance, equity, available margin and unrealized results. An execution log should display both successful simulated events and rejected proposals. Rejections are valuable operational information and should not be hidden simply because they do not produce trades.

The extension should avoid presenting decorative confidence percentages as calibrated probabilities. If a strategy score is shown, its meaning and limitations should be documented. The interface should remain usable when a quote is unavailable or when a provider disconnects, with clear status messages rather than fabricated prices.

## Market data and validation

Earlier development explored a MetaTrader 5 integration and encountered a stale or unavailable market data condition. This experience informs the proposed fail-closed behaviour: if the engine cannot establish that the current quote is usable, it must not proceed with an order.

Freshness checks should account for the provider timestamp, local clock and expected market schedule. A closed market is different from a broken connection, but neither condition should be mistaken for a fresh executable quote. Invalid bid or ask values, unexpected instrument identifiers and missing metadata should also prevent a candidate from reaching execution.

Historical candles require their own validation. Missing intervals, duplicate timestamps and inconsistent price ranges can distort indicator calculations. The research environment should record data quality problems and make the affected evaluation period visible. It should never silently replace missing prices with invented observations.

## Strategy research

The proposed strategy layer is modular so that different research hypotheses can be evaluated independently. Trend following, momentum and volatility measurements are possible research inputs, not guaranteed sources of profit. A strategy should produce an explicit candidate action or a decision to remain inactive, accompanied by the observations and configuration that led to it.

A reproducible evaluation requires fixed input data, documented parameter values and consistent treatment of transaction costs. Historical analysis should distinguish the period used to develop a hypothesis from the period used to evaluate it. Repeatedly adjusting parameters after inspecting evaluation results undermines the usefulness of that evaluation.

Strategy performance should be described using multiple measures rather than win rate alone. The size of gains and losses, transaction costs, drawdown and the number of observations all influence interpretation. A high historical win rate can coexist with substantial losses. No performance target or profitability claim is established by this repository.

## Risk management

Risk management is a separate decision boundary, not a cosmetic dashboard setting. A proposed order must be checked against current account information, instrument constraints, configured exposure limits and the availability of reliable market data. Missing information should cause rejection rather than optimistic assumptions.

The intended controls include maximum account exposure, per-instrument limits, restrictions on simultaneous positions and a mechanism to suspend new orders. Position sizing should respect instrument quantity increments and the currency in which account risk is measured. Exit instructions should be validated against provider capabilities before they are accepted.

A stop mechanism should have clearly defined semantics. Preventing new orders is different from cancelling pending orders or closing existing positions. These actions should not be conflated in the interface. A future live implementation would require additional independent safeguards, explicit authorization and reconciliation against broker records.

## Paper trading workflow

Paper execution is designed as a controlled simulation. A candidate begins with a validated market observation, passes through strategy evaluation and is then submitted to the risk gate. Approved proposals enter the simulator; rejected proposals produce a reason that can be inspected later.

The simulator should distinguish submitted, accepted, partially filled, filled, cancelled and rejected states where applicable. Simulated fills should incorporate documented assumptions about spreads, fees and slippage. An order should not be marked as filled merely because the strategy produced a signal.

Account calculations should update consistently as simulated positions change. Realized results and unrealized results should be tracked separately. A reset operation should explicitly identify the simulated account being reset and should not erase audit information unexpectedly. This design supports repeatable experiments and clearer debugging.

## Security and privacy

Broker credentials must never be committed to a public repository or embedded in frontend bundles. A future backend should obtain secrets through an appropriate local configuration or secret management mechanism. Logs should redact tokens and other sensitive values before persistence.

The extension should request only the browser permissions needed for its documented functionality. Messages crossing the extension and backend boundary should be validated. A local service should not expose unrestricted execution endpoints to arbitrary websites. Any future real account integration must distinguish authentication from authorization to place orders.

## Testing and restoration roadmap

The original implementation is unavailable, so the following are proposed engineering milestones rather than completed work.

1. Reconstruct a deterministic market data fixture and normalized instrument model.
2. Implement the paper account and order lifecycle independently of external providers.
3. Add risk validation and tests for stale quotes, missing metadata and exceeded limits.
4. Build the browser dashboard around simulated events and explicit engine states.
5. Introduce a read-only market adapter and test disconnect and recovery behaviour.
6. Add historical evaluation with documented costs and reproducible configuration.
7. Review permissions, secret handling and operational failure modes.

Testing should include unit coverage for account calculations, integration coverage for the decision pipeline and interface checks for loading, disconnected and error states. A future release should document how to reproduce these checks. No installation command is supplied because the current repository does not contain the complete runnable application.

## Visual identity

![Design palette](docs/portfolio/palette.svg)

The visual direction prioritizes readable numerical information, clear mode indicators and consistent status colours. The existing illustrations describe design intent, not screenshots of a verified application. Additional generated dashboard concepts are intended to demonstrate the proposed interface only; any numbers displayed in them are fictional examples, not trading results.

## Limitations

This repository preserves a technical project concept and its recovered requirements. It does not provide a deployed service, verified trading strategy, functioning broker integration or audited execution system. The documentation is intended for software engineering discussion and portfolio review, not as investment advice or a recommendation to trade.

---

Project by Chaital Srivastava.

## Reconstructed reference code

[`reference/risk_gate.py`](reference/risk_gate.py) is a newly reconstructed, standalone python example illustrating one part of the proposed architecture. It is not recovered original source or a complete application. It has not been independently tested.
