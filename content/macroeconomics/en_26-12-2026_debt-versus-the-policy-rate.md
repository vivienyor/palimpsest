---
title: "Debt Versus the Policy Rate: Two Geometries of Vulnerability"
series: "Autonomy Without a Guarantor (v.3)"
code: "A3"
author: "Vivien Yor"
orcid: "0009-0009-7030-8151"
version: "v.3"
date: "24-12-2026"
languages: ["en"]

---


**Series Author:** Vivien Yor (ORCID: 0009-0009-7030-8151)  
**Status:** Release A3 (`v.3`, bridge paper of the series "Autonomy Without a Guarantor," data cutoff: December 24, 2026)

**Abstract.** The two preceding releases of this series documented two distinct types of vulnerability following the disappearance of an external guarantor: France pays for its *stock*—accumulated gross public debt near 120% of GDP and the sensitivity of debt service to sovereign spreads; Russia pays for its *flow*—expensive domestic capital, quasi-budgetary interest-rate subsidies, and the "netback — refining" nexus. This paper shows that "stock" and "flow" are not two separate worlds, but two points on the same curve: they differ not by the size of debt, but by its maturity structure, so vulnerability arrives through different channels—either via the repricing of already issued debt or via the cost of new borrowing here and now. Both trajectories are governed by a single equation from the series' fiscal-debt methodology (`M0`, `v.3`); the difference lies in which terms of the equation carry the variance. The paper establishes the conditions under which comparing the two economies is valid and derives a testable implication regarding the non-universality of the real-rate threshold.

**Keywords:** debt dynamics, real policy rate, debt maturity structure, sovereign spread, quasi-budgetary segment, rate threshold, France, Russia, scenario analysis.

---

## 1. Framing the Problem: Stock Versus Flow

In Release A1, France's vulnerability is framed through what has accumulated: gross public debt approaches 120% of GDP by year-end 2026 (117.4% on S&P's adjusted basis and roughly 119.3% on Treasury estimates), the fiscal deficit stays near 5.5% of GDP, and scenario runs through 2029 span 118.0% (a return to primary surplus alongside energy normalization) to 127.6–132.5% (stagflationary drift S4 or prolonged double shock S3). In Release A2, Russia's vulnerability is framed through current flows: a 14.00% key policy rate against 7.8% annual inflation yields a real policy rate near 5.8%—above the threshold $\rho^{\ast} = 5.0\%$—lifting the cost of both preferential lending programs and new market issuance by the Ministry of Finance.

At first glance, these read like two unrelated conversations. The case for a bridge paper rests on the opposite claim: both are realizations of a single debt mechanic, and the distinction lies not in the level of debt, but in its **maturity structure**—the distribution of outstanding obligations across maturities and rate fixings. Everything else follows from that distribution: which channel transmits a shock, how fast the feedback loop turns, and where the real-rate threshold lies beyond which investment slows noticeably.

## 2. A Single Coordinate System

Passport `M0 (v.3)` specifies the path of public debt $b_{t}$ (% of GDP) via the accumulation equation

$$b_{t+1} = (1 + \rho_{t})\,b_{t} - pb_{t+1},$$

where $\rho_{t}$ is the real cost of capital and $pb_{t+1} = fb_{t+1} + (ic_{t+1} - s_{t+1})$ is the primary balance (% of GDP), from which only net public-debt interest payments are excluded while budgetary interest-rate subsidies on preferential lending programs $s_{t+1}$ remain inside $pb_{t+1}$. In Release A1, France is written in the nominal form of the same recursion:

$$d_{t} = \frac{1 + r_{t}}{1 + g_{t}}\,d_{t-1} - pb_{t}.$$

The two forms are equivalent: with nominal interest rate $r_{t}$ and nominal growth $g_{t}$, inflation enters both numerator and denominator and cancels out, leaving the real factor $(1 + \rho_{t})/(1 + \gamma_{t})$ with real output growth $\gamma_{t}$—because the debt-to-GDP ratio is real by construction. For the French contour (debt around 117.4–119.3% of GDP), the denominator $(1 + \gamma_{t})$ is material, whereas in the Russian block of `M0 (v.3)` it is omitted at low debt and $\bar{g} \approx 1.2\%$ per year as an adjustment of only a few tenths of a percentage point of GDP. That equivalence guarantees validity: **the two economies are compared in a single coordinate system not for convenience, but because their equations describe the same object in two notations**.

The core distinction follows directly from the accumulation equation. The debt path responds to two terms: the multiplier $(1 + \rho_{t})$ and the primary balance $pb_{t+1}$. Identical mechanics do not imply identical channels: in France, shocks hit primarily the multiplier—via spreads and the repricing of a rolling debt pyramid; in Russia, shocks hit primarily the primary balance—via export netbacks and pricier subsidized lending programs $s_{t}$. "Stock" and "flow" answer one question: *which term in the equation carries the variance*.

## 3. Geometry of the Stock: France

The defining feature of the French geometry is that the debt has already been issued. A large share of the OAT pyramid carries coupons locked in years ahead; current market pricing touches only the slice maturing and refinancing in a given year, plus new issuance funding the deficit. Three implications follow.

First, **debt-service inertia**. At an effective nominal interest rate $r_{t}$ of 2.65–3.15% (Release A1 calibration), interest outlays rise slowly: rolling over a long-duration pyramid takes years, so even a sharp widening in spreads passes into interest spending gradually as bonds mature. The bad news is stretched out—yet persistent: a spread stuck at an elevated level lifts the effective nominal rate for years to come.

Second, **stock-scale leverage**. With debt near 120% of GDP, every percentage point on the effective nominal rate represents more than 1.2 pp of GDP in annual burden. Scenarios S3–S4 of Release A1 bring debt service to 4.5–5.2% of GDP by 2029—on par with the entire annual budget of the Ministry of the Armed Forces (roughly \$75 billion in 2026). This is where stock vulnerability turns political: the same fiscal envelope competes directly with sovereignty programs—the Rafale successor, the PANG aircraft carrier, and nuclear modernization.

Third, **the comparative denominator**. Germany's debt ratio of 64.6% of GDP under the same energy shock translates into roughly half the federal budget sensitivity to repricing—mechanically widening the rearmament pace gap between Paris and Berlin entering the 2030s. Stock vulnerability is measured not by "how much is owed," but by "how fast legacy debt rolls into expensive debt."

## 4. Geometry of the Flow: Russia

The Russian geometry is a mirror image. Public debt is several times lower than France's—yet almost the entire interest burden arises from **new** obligations and the quasi-budgetary segment: interest-rate subsidies on preferential lending programs $s_{t}$, which passport `M0 (v.3)` places inside the composite line $ic_{t}$ and retains inside the primary balance $pb_{t} = fb_{t} + (ic_{t} - s_{t})$. Three implications follow.

First, **the policy rate bites immediately**. New OFZ issuance clears on the current yield curve; preferential credit rolls over at the current key rate. The delay between a rate shock and its fiscal impact is measured in quarters rather than years—only the investment-response lag (12–18 months) applies, far shorter than rolling over a long-maturity pyramid.

Second, **dual pressure through the quasi-budgetary channel**. A high policy rate not only raises the Ministry of Finance's new market borrowing cost (the net debt-service component $ic_{t} - s_{t}$), but also expands the budgetary bill for subsidies on active preferential lending programs $s_{t}$, partially blunting the disinflationary effect of tight monetary policy itself. Under passport `M0 (v.3)`, a rate shock enters two distinct terms of the accumulation equation without double-counting: via the multiplier $(1 + \rho_{t})$ on public debt and via a smaller primary balance $pb_{t+1}$ from higher subsidies $s_{t+1}$.

Third, **decomposition confirms variance asymmetry**. At midpoint parameters $\bar{g} = 1.2\%$ and $\varphi = 0.275$, the scenario matrix of Release A2 reproduces the growth differential between the "tight" scenarios R1 and R3 with residuals of +0.02 and +0.05 pp—their divergence is explained primarily by the rate clamp. For R2, however, an external impulse of +0.54 pp remains, and for R4 a deduction of −0.37 pp: flow injects variance where stock would stay silent. The cumulative output gap of R2 versus R3 over 2027–2029 (roughly 4.8 pp of cumulative GDP at $\nu \approx 0.125$) plus 0.3–0.4 pp of GDP from rate differentials in $ic_{t}$ yields an overall-balance gap of roughly 0.9–1.0 pp of GDP by 2029—passing directly into $b_{t}$.

## 5. The Feedback Loop: Broad Versus Narrow

Loop speed brings both geometries into a single frame.

**France: slow and broad.** Higher rates raise the rollover cost of the debt pyramid; the effect accumulates in proportion to the share of debt maturing each year. The loop is delayed, yet spans the entire debt overhang—at 120% of GDP, even modest annual shifts in the effective nominal rate produce large absolute sums. The flip side of slowness is predictability: refinancing calendars are known well ahead, markets and ministries see them months in advance, so a "stock" breakdown arrives with warning.

**Russia: fast and narrow.** Higher rates raise subsidy outlays $s_{t}$ almost immediately—before monetary disinflation finishes working through. The effect is "narrow" (the quasi-budgetary segment is bounded in size), yet rapid and recurring period after period. A "flow" breakdown does not wait for an auction calendar: a netback or exchange-rate shock moves the primary balance within the year.

Different loop speeds impose different management priorities: stock geometry rewards stewardship of the debt _calendar_ (duration and investor base), whereas flow geometry rewards stewardship of the policy-rate _level_ and netback volatility. That contrast leads directly back to reserves and fiscal flexibility as substitutes for a missing guarantor—the subject of closing Release A5.

## 6. The Threshold $\rho^{\ast}$ and Economic Structure
Passport `M0 (v.3)` sets the threshold $\rho^{\ast} = 5.0%$ in the one-sided clamp $g_{t} = \bar{g} - \varphi,\max!\left(0,, \rho_{t-1} - \rho^{\ast}\right)$: above it, private investment outside defense-industrial and infrastructure contours is deferred. Crucially, this threshold is a property of the economy rather than the model: it depends on what share of investment responds to the cost of capital.
For Russia, where a substantial share of investment sits in rate-insensitive contours while the remaining private segment reacts sharply, the threshold bites early: at $\rho_{2026} \approx 5.8%$ in the baseline, the channel is already active, and Release A2's decomposition puts its contribution between −0.45 pp (R3) and +0.46 pp (R2). For France, where investment sensitivity to the real rate is diluted by budget-cycle inertia and a relatively insulated corporate sector, the threshold is likely shifted upward—though for now that remains a qualitative proposition rather than a calibration.
Testable implication: **calibrations of $\varphi$ and $\rho^{\ast}$ should differ systematically across economies rather than randomly**. If output sensitivity to excess real rates in France turns out to match Russia's, the hypothesis of a non-universal threshold is refuted—itself a substantive finding. Closing Release A5 specifies the protocol for that test; for now, both calibrations remain explicitly marked as author's judgments.

## 7. Conditions for a Valid Comparison

Comparing the two geometries holds only when three conditions are met.
First, **a single convention for $pb_{t}$**. In France, the counterpart to Russia's quasi-budgetary segment consists of state guarantees and off-budget support facilities omitted from standard primary-balance definitions. Passport `M0 (v.3)` locks the rule: contingent and quasi-fiscal operations enter $pb_{t}$ at expected cost—guarantees at cohort-average expected call cost, and subsidies $s_{t}$ at realized budgetary outlay (moving from $fb_{t}$ to $pb_{t}$ adds back only net debt service $ic_{t} - s_{t}$). Excluding these items is allowed only as an explicit sensitivity check, never as the baseline specification.
Second, **aligned calendar bases**. French scenario paths rely on rating-agency and European projections under one discretization, whereas the Russian matrix draws on the [Bank of Russia](https://www.cbr.ru/eng/)'s December survey consensus and Ministry of Finance budget benchmarks under another. Differing bases do not bar directional comparisons (signs and orders of magnitude remain robust), but they rule out naive point-to-point comparisons.
Third, **guarding against map overlay**. A bridge paper risks collapsing into a summary of the first two releases. The sole safeguard is requiring every section to add a claim absent from both source papers. Here those additions are the equivalence of nominal and real notations, the contrast in feedback-loop speeds, and the hypothesis of a non-universal threshold.

|**Parameter**|**France (stock geometry)**|**Russia (flow geometry)**|
|---|---|---|
|Gross debt, 2026 baseline|≈117.4–119.3% of GDP|several times lower|
|Carrier of interest burden|issued pyramid rolling over|new OFZ issuance and quasi-budgetary subsidies $s_{t}$|
|Equation term carrying variance|$\rho_{t}$ via spreads and repricing|$pb_{t}$ via netbacks and subsidies $s_{t}$|
|Feedback-loop speed|slow, broad (years)|fast, narrow (quarters)|
|Threshold $\rho^{\ast}$|likely higher, uncalibrated|≈5.0%; clamp already active at baseline|
|Model dispersion, 2029|118.0% (S2) — 122.5% (S1) — 127.6–132.5% (S4/S3)|R2−R3 overall-balance gap of 0.9–1.0 pp of GDP|

## 7. Conditions for a Valid Comparison

_Note: numerical entries come from Releases A1 and A2 and passport `M0 (v.3)`; the threshold row for France is a qualitative hypothesis._

## 8. Conclusions

**Robust.** "Stock" and "flow" are realizations of a single debt mechanic; the difference is governed by debt maturity structure and by which term of the accumulation equation carries variance. This conclusion does not depend on specific calibrations—only on how the data are structured.
**Robust in sign, less so in magnitude.** The feedback loop runs at different speeds: slow and sweeping in France, fast and targeted in Russia. Directional contrast is robust; exact speed ratios require maturity-redemption schedules for both countries.
**Hypothesis open to test.** The real-rate threshold $\rho^{\ast}$ is non-universal and shifts with economic structure; testing requires comparing $\varphi$ calibrations as laid out in Release A5.
**Condition of validity.** Comparison is valid under a unified primary-balance convention (`M0`, `v.3`: quasi-budgetary operations included in $pb_{t}$ at expected cost), aligned calendar bases, and explicit accounting of subsidies $s_{t}$.

The substantive takeaway of the bridge paper is straightforward: choosing between "stock" and "flow" is not choosing between bad and good, but between two configurations of dependence, each imposing its own warning horizon and policy toolkit. Autonomy, as closing Release A5 argues, consists not in eliminating dependence, but in choosing deliberately which kind to pay for.

## References

1. Vivien Yor. L'autonomie stratégique sous contrainte budgétaire : la France, l'architecture européenne de sécurité et le choc énergétique de 2026 (Release A1 of the series "Autonomy Without a Guarantor," `v.3`). Palimpsest, 2026. https://vivienyor.github.io/palimpsest/geopolitics/fr_23-12-2026_strategic-autonomy-under-fiscal-pressure
2. Vivien Yor. _Adaptation Under Binding Constraints: Russia's Foreign Policy, Macroeconomic Model, and Medium-Term Outlook at the Turn of 2026–2027_ (Release A2, `v.3`). Palimpsest, 2026. https://vivienyor.github.io/palimpsest/geopolitics/ru_24-12-2026_russia-adaptation_under_binding_constraints
3. Vivien Yor. _Methodology: Formalized Model of the Fiscal-Debt Trajectory Under Binding Constraints_ (Passport `M0`, `v.3`).  2026. https://doi.org/10.5281/zenodo.25626488
4. S&P Global Ratings. _France Outlook Revised To Negative On Fiscal Pressures; 'A+/A-1' Ratings Affirmed_. November 27–28, 2026.
5. Bank of Russia. _Macroeconomic Survey of the Bank of Russia: December 2026 Results_. Moscow, December 2026.
6. Bank of Russia. _Press Release Following the Board of Directors Key Rate Decision (14.00% per annum)_. Moscow, December 18, 2026.
7. Ministry of Finance of the Russian Federation. _Main Directions of Budget, Tax, and Customs-Tariff Policy and Long-Term Budget Forecast Through 2042_. Moscow, 2026.
