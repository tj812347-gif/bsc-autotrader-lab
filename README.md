# BSC AutoTrader Lab

A browser-based paper-trading dashboard for monitoring BNB, CAKE and ETH market pairs.

## Current capabilities
- Public 1-minute candle data from Binance REST API (refreshes every 30 seconds).
- EMA 9 / EMA 21 crossover paper strategy.
- Virtual starting balance: 100 USDT.
- Risk per trade capped at 2%; stop loss capped at 10%.
- Daily realized-loss guard capped at 5 USDT.
- Configurable take-profit and maximum position size.
- Local browser trade log and state persistence.

## Important limitations
- PAPER TRADING ONLY. No wallet connection, private key handling, transaction signing, or real orders.
- The strategy loop runs only while the dashboard remains open in a browser tab with network access.
- GitHub Pages is static hosting. It does not provide a persistent background worker or 24/7 scheduler.
- Browser localStorage is device/browser-specific and is not a cloud database.
- Public market API availability, rate limits, and regional connectivity may vary. If the feed fails, the bot does not open new positions.
- Fees, slippage, latency, and liquidity impact are not modeled. Paper results are not proof of future profitability.

## Deploy
GitHub Pages: repository Settings, Pages, Deploy from a branch, main, /(root).

## Safety
Never enter a wallet seed phrase or private key into this project. Do not use this browser-only prototype for live trading.
