---
title: "The Discount as the Price of Policy"
series: "Autonomy Without a Guarantor (v.3)"
code: "A4"
author: "Vivien Yor"
orcid: "0009-0009-7030-8151"
version: "v.3"
date: "24-12-2026"
languages: ["en"]
---

# The Discount as the Price of Policy

**Series Author:** Vivien Yor (ORCID: 0009-0009-7030-8151)  
**Status:** Release A4 (`v.3`, external contour of the series "Autonomy Without a Guarantor," data cutoff: December 24, 2026)

**Abstract.** This article closes the external contour of the fiscal-debt model (`M0`, `v.3`) left open in Release A2 ("Adaptation Under Binding Constraints"): the two unexplained scenario-decomposition residuals (+0.54 pp for R2 and −0.37 pp for R4) are moved out of "external noise" into explicit mechanics. Oil-and-gas revenues are decomposed into physical volume, realized FOB price (netback), and the exchange-rate translator; the sanctions discount is treated not as an exogenous shock, but as a function of the sanctions regime, logistics, buyer mix, and insurance coverage—that is, as the price of policy. Physical refining capacity is introduced as a slow state variable that sets a ceiling on netbacks regardless of the benchmark crude price. A second calibration step follows coefficients $\varphi$ and $\nu$ from passport `M0 (v.3)`: netback sensitivity to the discount and the refining-disruption deduction receive order-of-magnitude ranges, while the decomposition residuals are accounted for across discount, refining, and uncertainty-premium components. The political-economy takeaway is symmetric: once the discount becomes a function of policy, it also becomes a bargaining instrument—so the "price of policy" reads in both directions.

**Keywords:** export netback; sanctions discount; freight and insurance; oil refining; exchange-rate translator; oil-and-gas revenues; scenario decomposition; binding constraints.

---

## 1. The Mandate: Two Residuals

The decomposition in Release A2 ("Adaptation Under Binding Constraints," Section 4.2) produced a clean fit on the "domestic" scenarios and left two tails on the "external" ones:

| Scenario | 2029 growth decomposition residual (pp) | Status in Release A2 |
|---|---:|---|
| R1. Inertial adaptation | +0.02 | explained by the policy rate |
| R2. De-escalation | +0.54 | unexplained |
| R3. Double squeeze | +0.05 | explained by the policy rate |
| R4. Infrastructure-inflationary | −0.37 | unexplained |

Release A2's conclusion was cautious and exact: the real policy rate $\rho_{t}$ suffices to explain domestic-inertia scenarios, but not external-shock scenarios. This paper supplies the missing link. In the terms of passport `M0 (v.3)`, the residuals for R2 and R4 must be reproduced using explicit sensitivity parameters calibrated across the same scenario matrix—the second calibration step after $\varphi$ and $\nu$.

Series-wide caveat on scale: the calibrations below are authorial judgments meant to establish orders of magnitude, not point forecasts. No parameter is estimated by regression on historical data.

## 2. Anatomy of the Discount: What Makes Up the Price of Policy

In passport `M0 (v.3)`, the external contour enters $r_{t}^{\text{og}}$ "directly, without passing through the policy rate." This section unpacks that direct channel. The realized FOB price of Russian crude grades consists of four terms (the marine insurance surcharge is denoted $\sigma_{t}^{\text{ins}}$ so it does not collide with interest-rate subsidies $s_{t}$):

$$p_{t}^{\text{net}} = B_{t} - d_{t} - f_{t} - \sigma_{t}^{\text{ins}}$$

where $B_{t}$ is the Brent benchmark price, $d_{t}$ is the sanctions discount, $f_{t}$ is freight, and $\sigma_{t}^{\text{ins}}$ is the insurance surcharge. What separates these terms is their sensitivity to policy:

- **$B_{t}$ — market.** The benchmark quote responds to the global supply-demand balance; in spring 2026 it reached \$138.21/bbl at the peak of the Strait of Hormuz crisis, yet that trajectory has no single policy counterparty.
- **$d_{t}$ — policy.** The discount is a direct function of sanctions-regime design: price caps, insurance and vessel-classification restrictions, and access to Western maritime services. Principals sit on both sides of the table.
- **$f_{t}$ and $\sigma_{t}^{\text{ins}}$ — quasi-market buffers.** Longer shipping legs and insurance surcharges look market-priced on paper, yet their level is governed by sanctions classification; in practice they represent a second form of the same discount.

Hence Thesis 4.1 of the roadmap: the discount is not an exogenous shock, but the price of policy. It reacts to regime design, buyer composition, and risk coverage; in model terms, $d_{t}$ is not a random draw, but a variable shaped from both sides and therefore analyzable as a bargaining variable.

## 3. Refining as a Slow State Variable

The second element of the external contour is physical refining capacity. In summer 2026, damage to primary and secondary refining units simultaneously curtailed higher-margin refined-product exports and forced resources back into balancing the domestic fuel market; the Bank of Russia explicitly cited the aftermath among supply shocks offset by tight monetary policy.

Formally, define the state variable $k_{t}$ as the share of available secondary refining capacity (catalytic cracking and hydrotreating). It carries three properties:

- **slowness.** Rebuilding secondary refining units is capital-intensive and slow (12–24 months given access to equipment and catalysts); over the 2027–2029 horizon, $k_{t}$ behaves as a trajectory rather than a one-off shock;
- **asymmetry.** Outages happen quickly (weeks), whereas restoration is slow; a netback ceiling set by $k_{t}$ is not lifted by expensive crude—product margins fall below crude margins when secondary units are offline;
- **fiscal duality.** Secondary refining downtime simultaneously reduces refined-product export receipts and raises domestic budget outlays required to stabilize the fuel market.

Hence Thesis 4.2: refining sets the netback ceiling independently of the crude price. That is why scenario R4—high Brent paired with prolonged outages—contributes negatively to growth: disruption costs eat into revenue.

## 4. The Exchange-Rate Translator: An Amplifier With Reversed Polarity

The third element is the nominal exchange rate $\varepsilon_{t}$, converting dollar receipts into rubles. Release A2 noted it without formalizing it; here it enters with three effects of opposite polarity:

| Effect | Direction | Mechanics |
|---|---|---|
| Revenue conversion | positive | ruble conversion of $p^{\text{net}}$ passes through in full: a weaker $\varepsilon$ partly offsets lower dollar revenue |
| Import-sensitive outlays | negative | a share of primary expenditures $e_{t}$ indexes to the exchange rate with pass-through coefficient $\lambda$ |
| Inflation and real rate | negative via $\pi_{t}$ | depreciation lifts inflation and keeps the nominal rate elevated, altering the clamp term $\max(0,\, \rho_{t-1} - \rho^{\ast})$ |

The third row is decisive: the exchange-rate translator feeds not only into the budget, but also into the production-investment channel of passport `M0 (v.3)`. Currency depreciation that cushions ruble oil-and-gas revenues simultaneously lowers the real policy rate $\rho_{t}$ at an unchanged nominal rate—partially masking monetary tightness (exactly as in R4). It acts as an amplifier with reversed polarity: insuring the revenue side while discharging the interest-rate side.

## 5. Formalizing the External Contour

### 5.1. The Oil-and-Gas Revenue Identity

In log-change approximation, the decomposition promised by Thesis 4.1 reads:

$$\Delta\ln r_{t}^{\text{og}} \approx \Delta\ln q_{t} + \Delta\ln\!\left(B_{t} - d_{t} - f_{t} - \sigma_{t}^{\text{ins}}\right) + \Delta\ln\varepsilon_{t}$$

where $q_{t}$ denotes physical shipment volumes. The three terms correspond to the volume, price (netback), and exchange-rate channels.

### 5.2. Calibration Across the Scenario Matrix

Midpoints of the ranges in Release A2's matrix define four netback configurations:

| Scenario | Brent midpoint (\$/bbl) | Discount midpoint (\$/bbl) | $p^{\text{net}}$ (\$/bbl) | Oil-and-gas rev. 2029 (% GDP) |
|---|---:|---:|---:|---:|
| R1 | 90 | 16 | 74 | 2.5 |
| R2 | 80 | 10 | 70 | 2.7 |
| R3 | 65 | 21 | 44 | 1.9 |
| R4 | 112.5 | 19 | 93.5 | 2.6 |

Pair R2–R3 is the cleanest comparison: a \$26/bbl netback gap corresponds to a 0.8 pp-of-GDP gap in oil-and-gas revenues, yielding an illustrative price sensitivity (calibrated to the scenario matrix, order of magnitude):

$$\alpha \approx 0.03\ \text{pp of GDP per \$1/bbl of netback}$$

Dispersion across pairs R1–R3 ($\alpha \approx 0.02$) and R1–R2 ($\alpha \approx 0.05$ with the opposite sign) points to the volume channel $\Delta\ln q_{t}$, which pulls in opposite directions in R2 (recovery in refined-product exports) and R3 (weaker global demand). Volume sensitivity $\beta$ remains an open calibration (Section 9).

Next comes the refining deduction. On price sensitivity alone, R4 should deliver oil-and-gas revenues 0.5–0.6 pp of GDP above R1 (netback \$93.5 vs. \$74/bbl). The actual gap is 0.1 pp. That shortfall defines the deduction:

$$\kappa \approx 0.5\text{–}0.6\ \text{pp of GDP}$$

—the refining-and-logistics deduction under prolonged outages: lost secondary-refining margins, longer shipping legs, and higher domestic fuel-stabilization costs. This is the quantitative form of Release A2's R4 paradox: expensive crude without working refining does not convert into budget revenue.

### 5.3. Accounting for the R2 and R4 Residuals

The growth-decomposition residuals break down across external-contour components (authorial decomposition, order of magnitude):

**R2: +0.54 pp**
- discount narrowing of \$6–8/bbl relative to R1—cost relief and investment response: ≈ +0.20 pp;
- recovery in refining utilization—return of refined-product exports: ≈ +0.15 pp;
- unwinding of the uncertainty premium (de-escalation regime and longer planning horizon): ≈ +0.20 pp.

**R4: −0.37 pp**

- logistics disruptions and longer haul distances under high crude prices: ≈ −0.15 pp;
- secondary refining downtime—lost margins and rerouted flows: ≈ −0.12 pp;
- inflationary cost pressure on import-sensitive expenditure lines: ≈ −0.10 pp.

An essential caveat applies: growth sensitivity to the external contour (roughly 0.02 pp per $1/bbl of netback, calibrated to pair R2–R3) is not applied continuously across all scenarios—otherwise R1, whose netback sits close to R2's, would pick up an impulse it lacks. The external contour operates through discrete regimes (crisis, de-escalation, outages) rather than a smooth price function; that is a stated model boundary recorded in Section 9, not a hidden parameter.

## 6. Separation From the Interest-and-Subsidy Channel
The overlap risk flagged in the roadmap—between the external contour and the interest-and-subsidy channel—is separated explicitly:

- **inside $r_{t}^{\text{og}}$** sits everything occurring before receipts reach the treasury: volume, netback, and exchange-rate conversion. The discount, freight, and insurance surcharge $\sigma_{t}^{\text{ins}}$ belong here;
- **inside $ic_{t}$** sits everything happening to collected funds: net public-debt interest $(ic_{t} - s_{t})$ and preferential-lending subsidies $s_{t}$ (retained inside $pb_{t}$ under passport `M0`, `v.3`). The exchange rate enters only via obligation indexation and is excluded here;
- **inside $\rho_{t}$** sits everything the exchange rate and inflation do to the real policy rate: the third effect of the translator in Section 4.

Thus the exchange-rate channel appears in all three elements, each time through a distinct mechanism; conflating them would merely repeat Release A2.

## 7. Political Economy: The Price of Policy in Both Directions

Thesis 4.5 of the roadmap: once the discount becomes a function of policy, it also becomes a bargaining instrument—in both directions:

- **for the sanctioning side**, the discount is a pressure lever with diminishing returns: too wide a discount incentivizes workarounds, shadow-fleet routing, and shifts in insurance jurisdictions, eroding the instrument itself;
- **for the Russian side**, the discount is the price of de-escalation: scenario R2 implies that narrowing the discount by $6–8/bbl corresponds to roughly 0.5 pp of annual GDP growth—the market quote on political compromise;
- **for buyers**, it yields monopsony rent: asymmetric bargaining power among a limited pool of buyers turns the discount into a negotiated margin sensitive to the duration of the Middle East crisis and Asian corridor capacity.

The substantive conclusion follows directly: the "price of policy" reads both ways—the discount measures both pressure on Russia and the price the external contour charges for easing it. Under passport `M0 (v.3)`, $d_{t}$ cannot be treated as exogenous in any scenario unless explicitly stipulated.

## 8. Conclusions

**Robust.** The two residuals from Release A2 are explained by explicit external-contour mechanics: R2 by discount narrowing, refining recovery, and a lower uncertainty premium; R4 by logistics disruptions, secondary refining downtime, and inflationary cost pressures.
**Robust.** The refining deduction under prolonged outages is roughly 0.5–0.6 pp of GDP in oil-and-gas revenues; high crude prices do not offset it because refining physics, not exchange quotes, sets the netback ceiling.
**Robust in sign.** Oil-and-gas revenue sensitivity to netbacks is on the order of 0.03 pp of GDP per $1/bbl; the exact magnitude depends on the volume channel, which remains open.
**Robust in sign.** The exchange-rate translator cushions revenue while discharging the policy-rate channel: depreciation lowers the real policy rate at an unchanged nominal rate, partially masking monetary tightness (as in R4).
**Open hypothesis.** As a bargaining instrument, the discount exhibits diminishing returns for the sanctioning side; testing requires data on shadow-fleet composition and insurance-jurisdiction shifts beyond the scope of this release.

 Boundaries and Open Questions

- **Fragmentary data.** Discounts, freight, and the insurance surcharge $\sigma_{t}^{\text{ins}}$ are observed in snapshots rather than continuously; calibrations are stated as ranges rather than point values.
- **Volume channel.** Sensitivity $\beta$ to physical volumes is left uncalibrated: scenario pairs imply conflicting magnitudes, and leaving it open is the honest choice.
- **Discreteness of the external contour.** Growth sensitivity to netbacks operates across regime states rather than continuously; formalizing the "external state" belongs to a later methodology iteration.
- **Link to Release A3.** The bridge paper ("Debt Versus the Policy Rate") operated solely on domestic channels, treating external residuals as the mandate for this release. Passport `M0 (v.3)` records $\alpha$ and $\kappa$ as "author's (order-of-magnitude)."
- **Portability.** Whether a "discount as the price of policy" operates in non-sanctioned economies (Release A5 candidates: Turkey, India, and Brazil) remains open; there, country risk premia and trade-insurance costs play the analogous role.

---

## References

1. Ministry of Finance of the Russian Federation. Information on the Formation and Use of Additional Federal Budget Oil-and-Gas Revenues in 2018–2026. — [minfin.gov.ru](http://minfin.gov.ru/).
2. Bank of Russia. Board of Directors Key Rate Decision of December 18, 2026 and Monetary Policy Press Conference. — [cbr.ru](http://cbr.ru/).
3. Vivien Yor. _Adaptation Under Binding Constraints: Russia's Foreign Policy, Macroeconomic Model, and Medium-Term Outlook at the Turn of 2026–2027_ (Release A2, `v.3`) Palimpsest,2026 https://vivienyor.github.io/palimpsest/geopolitics/ru_24-12-2026_russia-adaptation_under_binding_constraints
4. Methodology: Formalized Model of the Fiscal-Debt Trajectory Under Binding Constraints_ (Passport `M0`, `v.3`). 2026. https://doi.org/10.5281/zenodo.25626488
