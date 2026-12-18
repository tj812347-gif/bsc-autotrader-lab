# BSC AutoTrader Lab

A browser dashboard plus a scheduled cloud paper-trading simulator for BNB, CAKE and ETH market pairs.

## Dashboard
Open the GitHub Pages site to view the market monitor, local paper simulator, and cloud paper-engine status.

## Scheduled cloud paper engine
- GitHub Actions schedule: every 5 minutes (GitHub may delay or skip scheduled runs).
- Public Binance 1-minute candle data.
- EMA 9 / EMA 21 crossover strategy using closed candles.
- Virtual starting balance: 30 USDT.
- Stop loss: 10%; take profit: 5%.
- Risk per trade: 2% of virtual balance; maximum position: 6 USDT.
- Daily realized-loss guard: 1.50 USDT.
- Persistent state: `data/paper-state.json`, committed to this repository.
- Dashboard reads cloud state from the public raw GitHub file.

## Important limitations
- PAPER TRADING ONLY. No wallet connection, private key handling, transaction signing, or real orders.
- GitHub Actions is a scheduled runner, not a guaranteed continuously running server. Runs may be delayed or skipped; this is not reliable 24/7 execution.
- The browser-local simulator runs only while its page remains open. Cloud paper state is separate.
- Fees, slippage, liquidity impact, and execution latency are not modeled.
- Binance public API availability and regional connectivity may vary. If market data fails, the workflow reports an error and should not create a new position.
- Paper results are not evidence of future profitability.

## Deploy
GitHub Pages: repository Settings → Pages → Deploy from a branch → main → /(root).

## Safety
Never enter a wallet seed phrase or private key into this project. Do not connect real funds to this prototype. Live trading requires a separately secured backend, independent security review, monitoring, and explicit owner approval.


## Live trading status
**LIVE TRADING IS DISABLED.** See [Live trading readiness](LIVE_TRADING_READINESS.md) and [the fail-closed example config](config/live-config.example.json). This repository is not a production live-trading bot. Never place a wallet seed phrase or private key in this repository, the dashboard, or this chat.
