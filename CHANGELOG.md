# Changelog

## [Latest] - AI Stock Analyzer Enhancements

### Added
- **More Stock Options**: Expanded the quick-select suggestion pills from 10 to 15 stocks. Added options include `MSFT`, `NVDA`, `META`, `NFLX`, and `DIS`.
- **Technical Indicators**: Added 10-day Simple Moving Average (SMA) and Daily Return percentages calculations to the backend using data from `yfinance`.
- **Google Fonts**: Integrated the `Inter` font family for richer, more modern typography.
- **Animated Loader**: Added a sleek spinning CSS animation replacing the static loading text.

### Changed
- **Algorithm Enhancements**: Re-engineered the ML prompt so that Gemini now acts as a Quantitative Analyst. It utilizes the freshly computed 10-day SMA and historical trends from an expanded 1-month market history scope (rather than just 5 days).
- **Interface Upgrades**: 
  - Overhauled container UI to employ deeper glassmorphism (darker tint, bolder blur, nuanced inner drop-shadows).
  - Improved layout spacing (`padding` and `border-radius`).
  - Implemented dynamic hover effects via scaling on the stock suggestion pills.
  - Enhanced the `BUY`, `SELL`, and `HOLD` action texts with neon glows and vivid coloring.

### Improved
- General application loading responsiveness and visual feedback.
- More specific and deep reasoning provided by the AI analysis via the updated prompt.
