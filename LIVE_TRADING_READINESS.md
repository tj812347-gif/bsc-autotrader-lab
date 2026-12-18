# Live trading readiness — BSC AutoTrader

## Current state
**LIVE TRADING IS DISABLED.** The current repository contains a paper simulator and a public dashboard. It does not sign transactions, hold wallet credentials, or send swaps. The sample configuration at `config/live-config.example.json` is deliberately fail-closed.

## Why this cannot be switched on in GitHub Pages
GitHub Pages is static hosting. Browser JavaScript is not a safe place for a wallet private key. GitHub Actions scheduled jobs are not a continuously running execution service and are unsuitable as the sole runtime for a 24/7 trading system. Never paste a seed phrase or private key into an issue, chat, source file, website field, or Git commit.

## Required production architecture
1. A separately deployed backend/worker on a reliable host, with health checks, process supervision, monitoring, and an emergency stop.
2. A dedicated hot wallet funded only with the amount explicitly approved for trading; keep the rest of the user's assets elsewhere. Do not reuse a main wallet.
3. Key custody through a managed secret store or isolated signer. The key must never be exposed to the browser, logs, Git repository, dashboard, or ordinary environment dumps.
4. BSC mainnet RPC with failover, chain-ID verification (56), nonce management, transaction simulation, gas limits, receipt confirmation, and reorg/error handling.
5. A reviewed DEX integration with a fixed router allowlist, token allowlist, USDT contract verification, liquidity/depth checks, maximum price impact, slippage caps, and protection against honeypots/tax tokens/blacklisted transfers.
6. Hard risk controls enforced server-side: max $6 position, max 2% account risk per trade, 10% stop, 5% take-profit, $1.50 daily realized-loss cap, one position maximum, cooldown after consecutive failures, and a kill switch. Stops are not guaranteed prices during gaps or low liquidity.
7. Monitoring and alerts for every submitted/reverted transaction, balance changes, stale prices, RPC failures, and stop conditions.
8. Independent code/security review and a sustained paper/testnet validation period before any mainnet transaction.

## Activation gates
Live execution must remain off until all of these are completed and explicitly approved:
- User confirms legal eligibility for the chosen exchange/DEX, hosting provider, and wallet services under their actual residence and applicable rules.
- User selects the exact DEX/router and exact token contract addresses. No arbitrary token trading.
- A dedicated wallet is created by the user locally and funded by the user. Never send its recovery phrase to anyone.
- Backend host, secret manager, RPC provider, monitoring, and emergency stop are operational.
- Transaction simulation and security tests pass, including malicious-token and liquidity edge cases.
- User separately confirms the maximum amount at risk and explicitly authorizes enabling live orders.

## Current parameters (user-approved ceiling; proposed, not a promise of performance)
- Initial capital ceiling: 30 USDT equivalent (hard maximum; never exceed).
- Max position: 6 USDT equivalent.
- Risk budget: 2% of account equity per trade (about $0.60 at $30 equity).
- Stop loss: 10%; take profit: 5%.
- Daily realized-loss cap: 1.50 USDT equivalent.
- Maximum concurrent positions: one.

A stop-loss order on a DEX is not automatically guaranteed: it requires an online keeper/worker and a successful swap at an available price. Fees, gas, slippage, MEV, failed transactions, token restrictions, and liquidity shortages can cause losses beyond the intended threshold. These settings are risk limits, not investment recommendations or profit guarantees.

## Do not do these things
- Do not put private keys or seed phrases into GitHub Secrets for this prototype, GitHub Pages, browser storage, or chat.
- Do not activate real orders from a public dashboard button.
- Do not claim 24/7 availability until production monitoring proves it.
- Do not bypass legal/geographic restrictions. A public blockchain does not remove applicable legal obligations.
