# A ₱4 rollback doesn’t make every diesel pump the same price

**TL;DR:** In the last Department of Energy (DOE) table before the Dec. 15–21 diesel rollback, monitored regular-diesel prices spanned more than ₱4/L in nine of 12 reported Metro Manila cities. That is a comparison of magnitudes, not a test of whether the rollback was passed on.

### Why it matters
A fleet dispatcher or holiday driver has two separate questions: how much this week’s price adjustment is, and whether a nearer station is a better buy. The rollback addresses the first. The DOE table illustrates how far apart posted prices can be within the same city, even before a rollback. It does not name stations or tell you today's price. Compare current quotes on a route you are already traveling before taking a detour.

### Findings
- **Dec. 8–14:** 9 of 12 reported cities had a regular-diesel spread greater than ₱4/L. The city-level median spread was ₱5.675/L (₱5.68 when rounded to two decimals); the largest was Pasay, ₱78.30–₱87.20/L (₱8.90). Quezon City spanned ₱77.00–₱84.70/L. Makati’s spread was ₱2.40. In Navotas the only populated seller-group pair was ₱84.00–₱84.00, not evidence of uniform prices in the entire city.
- **Prior-week check:** In the Dec. 1–7 table, 10 of the same 12 cities exceeded ₱4/L and the median spread was ₱6.70/L. This is not a same-station change; category and outlet coverage can vary.
- **Sensitivity:** Restrict both weeks to the 11 cities with at least two populated seller-group price pairs in both weeks: 9 of 11 in the later week and 10 of 11 in the earlier week exceeded ₱4/L; the later median was ₱5.80/L and the earlier median ₱6.70/L.
- **Trip math, not a savings forecast:** If a driver verifies a ₱2/L price difference today and needs 30 L, the maximum extra fuel cost they could spend on a detour before losing that price advantage is ₱60. That excludes time, tolls or queueing.

### Reproduce and audit
1. Open the first two 2026 December PDFs from the DOE index. The week labels are Dec. 1–7 and Dec. 8–14; monitoring footers give Dec. 1–4 and Dec. 8–11. Retrieved Dec. 17, 2026, Manila time. No Dec. 15–21 city pump-price table was listed in the 2026 December section during this check.
2. Run `pdftotext -layout` on both PDFs. Inspect the city blocks on pages 1–2; each city name appears once within its block. Use the row labeled DIESEL, not DIESEL PLUS. Take the two endpoints under OVERALL RANGE, not the `COMMON PRICE` column. Cross-check city labels against the displayed PDF. Include all 12 city rows with valid endpoints in each table; do not substitute data for unlisted places.
3. Subtract the lower endpoint from the upper in decimal pesos; compare each city’s difference strictly to ₱4. For the sensitivity, count populated paired price cells to the left of OVERALL RANGE, treating the independent column as a single seller group. Assert matching city rosters before comparing counts. Sort later-week differences descending for the chart.
4. No station IDs, observation counts, receipt prices or volumes are provided. Cities and observations are not population- or volume-weighted. The ranges are extrema of monitored observations, not a typical discount. Same-name cities are matched, not sellers or pumps. A later same-station dataset would be required to test pass-through. The benchmark does not establish why the spread exists.

### Primary sources
- [DOE NCR Pump Prices index](https://doe.gov.ph/data-and-prices/liquid-fuels/retail-pump-prices/ncr-pump-prices)
- [DOE Dec. 1–7 table, pp. 1–2](https://d24qbtp4vooyzi.cloudfront.net/api/media/file/NCR%20LF%20Price%20Monitoring%20for%201-7%20December%202026.pdf?prefix=dev%2Fmedia)
- [DOE Dec. 8–14 table, pp. 1–2](https://d24qbtp4vooyzi.cloudfront.net/api/media/file/NCR%20LF%20Price%20Monitoring%208-14%20December%202026.pdf?prefix=dev%2Fmedia)
- [DOE Dec. 15–21 rollback notice](https://doe.gov.ph/doe-announces-fuel-price-rollback-for-15-21-december)

Visual reference: [The Pudding, Population Mountains](https://pudding.cool/2018/12/3d-cities-story/) makes a distribution visible instead of relying on a headline number. This original chart uses sorted differences and a shared comparison line. Raw source files are not included in this report.

