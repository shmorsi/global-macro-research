# DEFENSE PACK: *Robots, Compute and r\**

How to defend every line of the flagship paper without notes. All numbers trace to `repo/outputs/results.json`, IFR PDFs or the sources in SOURCES.md. Data as of 15 Dec 2026.

---

## Part 1. Plain-English walkthrough, section by section

**Page 1: the call.**
- AI and robots are making US workers more productive: output per hour is up 2.25% a year since 2019, against 1.54% in 2004–19.
- Faster trend growth should raise the "neutral" interest rate, the rate that neither speeds up nor slows the economy.
- My central estimate of US neutral is 3.0%, with a high case of 3.9%.
- The 10-year Treasury at 4.86%, minus a 0.85% term premium, implies the market already thinks neutral is about 4.0%. So the good news is priced.
- Canada is not getting the productivity boom (0.39% a year) but is paying the global interest rate anyway.
- The trades follow from that: a steeper US curve, a narrower US–Canada yield gap, a weaker CAD, and AI-infrastructure equities over long bonds.

**§1 Priced vs view.** A table separating facts (what markets and central banks say) from my judgement. This is the variant perception: I am not more bullish on AI than the market. I think the market has already paid for it at the long end.

**§2 Data.** Two lines on one chart. US productivity jumped after 2019 and stayed high. Canada is flat. Canadian AI adoption is rising fast (6.1% → 12.2% → 19.2% of firms), but from a low base.

**§3 Engine.**
- *Compute:* information-processing equipment plus software added 1.02 pp to US GDP growth over the past year, about 44% of all growth, against 0.30 pp in 2015–19. The big four hyperscalers guide to about $730bn of 2026 capex.
- *Robots:* a record 603,307 industrial robots were installed worldwide in 2025, 59% of them in China. The US is the #2 market (38,428, +12%), and IFR's own slide title says reshoring policy drives US demand.
- *Demographics:* older countries automate more, but my test is weak (rho 0.48, n = 8, p = 0.23).
- *Power:* electricity prices are up 3.74% y/y, against about 0.5% a year in 2015–19.

**§4 Growth accounting.** Splits productivity into three buckets: more capital per worker, better-skilled workers, and TFP (the "doing more with the same" residual). US TFP went from 0.59% to 1.09% a year, about half the size of the 1990s acceleration. Canada's TFP is negative (−0.28%) and its capital deepening collapsed to 0.28%.

**§5 History.** Electricity and computers both took about a decade to show up in productivity, then delivered about +1.5 pp a year for about a decade, then faded. The 1990s boom did not move estimated r* much (2.59% → 2.63%).

**§6 r\* model.**
- The workhorse formula: r* = c × trend growth + other stuff (z).
- If AI adds 1 pp to trend growth and c = 1, r* rises 1 pp.
- I tested whether faster productivity has actually come with higher real yields in US data since 1971. It hasn't, robustly (slope −0.84, p = 0.16), so I size modestly and prefer relative-value trades.

**§7 Scenarios.** Three cases based on the published range of AI estimates: Acemoglu low (0.07 pp TFP), BoC/OECD central (0.4), Goldman high (1.0). These give US neutral of 2.5 / 3.0 / 3.9% and a 10-year fair value of 3.35 / 3.85 / 4.75%. The market is at 4.86%.

**§8 Inflation and central banks.**
- The capex boom adds demand before it adds supply, so inflation comes first and disinflation later. US core PCE is 3.26% and the Fed has hiked to 3.88%.
- The Fed's long-run dot rose from 3.0% to 3.4% in a year. BoC staff raised their US neutral range to 2.50–3.50% explicitly because of AI.
- The BoC hiked to 2.75% but kept Canada's neutral at 2.25–3.25%.

**§9 Geopolitics.**
- China leads on robot volume and humanoid makers, the US on AI capex.
- China's share of US imports fell from 21.8% to 7.8%.
- US factory construction is 2.18x its 2015–19 average, but manufacturing jobs are flat: robots, not workers.
- For markets, that means higher investment demand and duration supply (higher r* and term premium, a steeper curve), capital flowing into USD, and Canada exposed to tariffs without the capex.

**§10 Prosperity.**
- US GDP per capita grew 1.78% a year against Canada's 0.12%. Canada fell from 73.9% to 66.8% of the US level.
- US workers' share of income fell 6.3 index points. Median real weekly pay rose only 0.32% a year.
- The boom pays capital first.

**§11 How to invest it.**
- Cross-asset trades, plus sector themes: compute and semis, power and grid, automation, and adopters vs the disrupted.
- Canadian banks: rates barely matter to bank earnings (RBC: ±100 bp moves NII about 1%). Credit is what matters, and a productivity-starved Canada paying global rates is a credit headwind. So: neutral, prefer capital strength.

**§12 Signposts.** Three change-my-mind signals, a dashboard and a pre-registered scorecard: 9 of 10 pass by rule, T4 fails, and T5, T6 and T9 are thin.

**§13 Methods.** All textbook: growth accounting, OLS with Newey-West, Spearman rank correlation, scenario arithmetic.

---

## Part 2. How each number was computed

| Number | Computation |
|---|---|
| US productivity 2.25%/yr | 100 × ln(OPHNFB 2026Q3 / 2019Q4) ÷ 6.75 years (FRED OPHNFB) |
| 2004–19 1.54%/yr | same, 2004Q4 → 2019Q4, ÷ 15 |
| Canada 0.39%/yr | same on StatCan 36-10-0206-01 business-sector labour productivity |
| TFP 0.59 → 1.09 | annual BLS private nonfarm TFP (MFPNFBS), log growth 2004–19 and 2019–25 |
| Growth-accounting rows | BLS/StatCan published contributions, annualised; the three parts sum to productivity (residual 0.00) |
| Tech capex 1.02 pp | mean of the last 4 quarterly BEA contributions to real GDP growth: IPE (Y034RY2Q224SBEA) 0.65 + software (B985RY2Q224SBEA) 0.37 |
| 44% of growth | 1.02 ÷ 2.30 (mean annualised q/q real GDP growth over the same 4 quarters) |
| Electricity 3.74% vs CPI 3.73% | 12-month % change, CUSR0000SEHF01 and CPIAUCSL, Nov 2026 |
| Labour share 99.6 → 93.3 | PRS85006173 levels, 2019Q4 and 2026Q3 (2017 = 100) |
| Real median weekly earnings +0.32%/yr | annualised log change of LES1252881600Q since 2019Q4 |
| GDP per capita 1.78% vs 0.12% | ln(2025/2019) ÷ 6, World Bank constant-US$ series via FRED |
| 73.9% → 66.8% | Canada level ÷ US level, same series (constant 2015 US$, market exchange rates; not PPP) |
| China import share 21.8 → 7.8% | 12-month sum IMPCH ÷ 12-month sum IMP0004 |
| Manufacturing construction 2.18x | TLMFGCONS Oct 2026 ($168.6bn) ÷ 2015–19 mean ($77.4bn) |
| Robots 603,307 / 354,226 / 38,428 | IFR Executive Summary, PDF pp. 4–5 (published, not computed) |
| China 59%, 55% domestic suppliers | IFR press presentation, pp. 14–15 |
| Density 323 vs 242 → +33.5% | IFR 12 Nov 2026 release; 323/242 − 1 |
| 9.2x | 354,226 / 38,428 |
| T6 rho 0.48 | Spearman rank correlation of IFR density vs World Bank 65+ share, 8 economies |
| HLW r* | NY Fed HLW workbook, 2026Q3 row: US 1.09% (g 2.56, z −1.69); Canada 1.81% |
| Implied neutral about 4.0% | UST 10-yr 4.86 − Kim-Wright term premium 0.85 = 4.01 |
| Scenarios | (1) Strip the AI already in the BoC baseline: US potential 2.4 − 1.5 × 0.4 = 1.8. (2) Add 1.5 × scenario TFP: 1.8 + 1.5 × {0.07, 0.4, 1.0} = 1.9 / 2.4 / 3.3. (3) Δr* = c × Δg vs the 2.4 baseline: −0.5 / 0 / +0.9. (4) Neutral = 3.00 + Δr*. (5) Fair value = neutral + 0.85 TP |
| 1.5 multiplier | OECD (2024) p. 11: TFP gains raise labour productivity by about 1.5x through induced capital deepening |
| Canada scenarios | Canada TFP = half the US effect; baseline 1.5% with 0.2 pp from AI; neutral midpoint 2.75%; optional 50% pass-through of US Δr* |
| Neutral gap 15 bp (central) | US 3.00 − Canada 2.85 |
| T4 | OLS: real 10-yr (GS10 − LW inflation expectations) on trailing 10-yr productivity growth, quarterly averages 1971Q1–2026Q3; Newey-West 8 lags; slope −0.84, s.e. 0.60, p = 0.16, n = 223 |
| 2s10s 14 bp; median 117 bp | DGS10 − DGS2 latest; median of daily values 1990–2019 |
| UST–GoC 130 bp, 99th percentile | DGS10 − BoC 10-yr benchmark; percentile vs daily history since 2000; post-2000 max 158 bp (3 Feb 2025) |
| USD/CAD 1.419 | FRED EXCAUS, Nov 2026 monthly average |

---

## Part 3. The 30 hardest questions, with crisp answers

**A. The core thesis**

1. **"Your own regression fails. Why should I believe productivity raises rates at all?"**
   Fair. T4 fails: the US slope is −0.84 and insignificant. The link holds in theory (Euler equation, return on capital) and in HLW's model, but the data are dominated by inflation regimes and the global saving glut. That is exactly why I don't trade outright duration on it. The trades are relative value (curve, cross-country spread) and I carry c = 0.5 as a low case.

2. **"HLW says US r\* is 1.09%, below Canada's. Doesn't that kill your story?"**
   It's the inconvenient fact, so it's in the paper. HLW's g is fine (US 2.56 vs Canada 1.96). The gap is the z term, the "everything else" bucket, at −1.69 for the US. HLW's own end-of-sample standard error is about 1.6 pp, so I treat it as noise around a growth signal, not a precise level.

3. **"How do you know this is AI and not post-COVID reallocation?"**
   I don't, fully, and I say so. The break starts in 2020, before generative AI went mainstream in late 2022. What I can say: the timing of tech capex (1.02 pp of GDP growth, triple 2015–19), the rise in TFP and the BoC staff work all point the same way. Attribution is risk (i) in the paper.

4. **"If the long end already prices your high case, why not just short duration?"**
   Because it's priced. Fair value in my high case is 4.75% and the market is 4.86%. The asymmetry is actually toward duration if AI disappoints (low case 3.35%), which is why the equity overweight carries a duration hedge.

5. **"Isn't 4.86% just cyclical, with core PCE at 3.26% and the Fed hiking?"**
   Mostly yes, and that's my point. Part of the 10-year is cyclical premium, which should fade before the structural part. That's the steepener logic: the front end falls more than the back when the cycle turns.

6. **"Why is the term premium constant in your fair value?"**
   For simplicity and transparency. Fair value moves one-for-one with it, and I flag a move above 1.25% as a re-anchor signpost. The paper also argues the structural direction is up (debt-financed capex, reshoring, supply fragmentation), which supports the steepener rather than an outright position.

7. **"Why c = 1?"**
   HLW fix it at 1 (SR 1063, PDF p. 43); the freely estimated LW version gets 1.10–1.13 (Table A2, p. 54). I show 0.5 to 1.1 as a range.

8. **"Why use the BoC's neutral ranges as anchors rather than your own model?"**
   They are published, explicit and AI-aware (SAP 2026-21), so I build from the official view and only change the AI input. That makes my variant view transparent.

**B. Robotics and AI capex**

9. **"China has 59% of installations. Why isn't China the productivity winner?"**
   Volume is not density or TFP. China's density (193) is still below Canada's (242) because its manufacturing workforce is huge, and Chinese aggregate productivity data are not comparable for this exercise. The paper uses China as the geopolitical and trade lens, not as a productivity case.

10. **"Your ageing test has n = 8 and p = 0.23. Why include it?"**
    Because I pre-registered it, and reporting it honestly matters. Direction right, evidence weak. It's context, not a load-bearing pillar.

11. **"Hyperscaler capex is a secondary source. Is $730bn real?"**
    It's the midpoint of company guidance compiled from Q3 releases (MSFT ~170, GOOGL 195–205, META 135–145, AMZN ~220). Definitions differ and EDGAR was blocked for me, so the paper flags it. The load-bearing number is BEA's 1.02 pp, which is official.

12. **"Isn't the capex boom just a bubble that ends like 2000?"**
    Possibly. 2000 is my historical analogy too. Signal 2 (hyperscaler guides cut while productivity falls below 1.5%) is precisely the bust scenario, and the trade then is long US duration.

13. **"Humanoids: hype?"**
    Yes, today. IFR counts nearly 7,000 sold in 2025 and calls them pre-commercial. I give them no macro weight. They matter only as a geopolitical signal: more than half of the 174 makers are Chinese.

14. **"Why do robot installations matter for rates at all?"**
    Through capital deepening and investment demand. More investment raises the demand for saving, so the natural rate rises. Robots also explain how reshoring happens without jobs (manufacturing employment 12,760k → 12,697k).

**C. Canada and FX**

15. **"Canada's spread is at the 99th percentile. Isn't that a reason Canada is cheap and CAD should rally?"**
    The bond spread and the currency are different trades. I expect the spread to narrow mostly via the US cyclical premium fading, not Canadian yields rising. The CAD view rests on the structural productivity and per-capita income gap (73.9% → 66.8% of US GDP per capita).

16. **"USD/CAD is already 1.419, well above its 2015–19 average of 1.305. Late?"**
    It's a structural, not tactical, view. I'd exit on evidence (Canadian productivity above 1.5% y/y for two quarters), not on a price level, which I'm honest is weaker risk management. A desk would add a stop.

17. **"Why would the BoC import a higher neutral?"**
    BoC staff use US neutral as the global proxy (SAP 2026-21), and capital is mobile. Canada can't keep long rates far below the US without a weaker currency.

18. **"Your Canada growth accounting stops in 2023."**
    That's the latest StatCan release. Productivity data run to 2026Q3 and tell the same story (0.39% a year).

**D. Inflation, power, central banks**

19. **"If productivity is up, why is US inflation 3.26%?"**
    Capex adds demand before supply. Data centres, chips and grid spending show up in GDP and prices years before the productivity payoff. The 1990s boom was disinflationary only after the investment phase.

20. **"Electricity beating CPI by 0.01 pp is a pass?"**
    By the pre-registered rule, yes. Economically, it's a tie, and I say so. The real signal is the comparison with 2015–19 (0.52% average) and electric-power output up only 0.32%: demand is rising faster than supply.

21. **"What would make the Fed cut despite AI?"**
    The low case: productivity rolls over, capex is cut and unemployment rises. Signal 2.

22. **"Why did the dots move, AI or deficits?"**
    Can't separate them cleanly. The BoC staff explicitly cite AI for their US neutral revision; the Fed doesn't decompose its dots.

**E. Geopolitics**

23. **"China's import share fell to 7.8%. Isn't that just transshipment via Mexico and Vietnam?"**
    Partly, yes. Bilateral import data overstate decoupling. I use it as a measure of direct exposure, and the factory-construction data (2.18x 2015–19) confirm real reshoring investment.

24. **"How exactly does the US–China race affect the term premium?"**
    Three channels: more investment demand (industrial policy, reshoring), more government borrowing (subsidies, defence), and more inflation uncertainty from fragmented supply chains. All three raise the compensation for holding duration.

25. **"What's the biggest geopolitical tail risk for your trades?"**
    A Taiwan or chip-supply shock. It would raise inflation and term premium (good for the steepener) but crush AI capex and equities (bad for the equity overweight). That's why the equity leg is hedged.

**F. Investing and banks**

26. **"Name me a stock."**
    I deliberately don't. I didn't build valuation work on individual names for this paper, and a theme isn't a price target. My one single-name call is RBC, in a separate initiation with a full DDM, residual-income and comps model.

27. **"Semis after this run: isn't valuation the whole risk?"**
    Yes, it's listed as the main risk. The macro evidence says the spending is real. Whether it's priced is a valuation question this paper doesn't answer.

28. **"Why are power and grid a winner if utilities are rate-sensitive and you expect higher r\*?"**
    It's a trade-off. Load growth and pricing power (electricity CPI 3.74%) vs higher discount rates. That's why I frame it as utilities with load growth and grid equipment, not the whole bond-proxy utility sector.

29. **"Doesn't a steeper curve help Canadian banks a lot?"**
    Less than people think. My RBC work shows a ±100 bp shock moves NII by about 1% (+C$399mm / −C$568mm), because hedges reprice slowly. Credit dominates: C$0.76 of EPS per +1 pp of unemployment, and the 2029 renewal peak (C$111.8bn).

30. **"Give me the whole thing in one sentence."**
    AI and robots are real and American, they justify a higher US neutral, but the 10-year already prices the bull case, so I'd own the curve and the capex beneficiaries rather than the level, and I'd fade Canada catching up.

---

## Part 4. Weakest points, and how to concede them

| Weak point | Graceful concession |
|---|---|
| T4 failed | "Right, and I put it on page 1. It's why the trades are relative value and modestly sized." |
| Attribution to AI | "I can't prove causation with aggregate data. What I can show is timing and the capex contribution. A micro study is the honest next step." |
| HLW r* contradicts the story | "Model estimates of r* have ±1.6 pp bands. I lean on growth, not the level." |
| T6 and T9 thin | "Pre-registered, so I report them. Neither carries the thesis." |
| Secondary capex source | "Flagged. The official BEA contribution does the work." |
| Targets are judgement | "Yes. They're anchored on historical medians and my r* gap, and labelled as judgement." |
| GDP per capita at market exchange rates | "It's constant-dollar, not PPP. The growth gap (1.78% vs 0.12%) is unaffected by that choice." |
| Scenario probabilities | "Subjective. The point is the asymmetry around the market price, not the exact weights." |
| No sector valuations | "Correct. Themes, not buy calls. Valuation is the next piece of work." |

---

## Part 5. Three signals that would change my mind

1. **US output per hour above 3% y/y for four straight quarters, with TFP above 1.5%.** The high case is real, the 10-yr is fair or cheap, and I'd close the UST–GoC tightener. (Now: 2.39% y/y.)
2. **Hyperscalers guide 2027 capex below 2026, while productivity slips below 1.5%.** The bust case: I'd flip to long US duration and cut the equity overweight. (Now: 1.02 pp tech contribution, about $730bn of guidance.)
3. **Canadian productivity above 1.5% y/y for two quarters, with AI adoption above 30% of firms.** Canada joins the boom, and I'd exit long USD/CAD. (Now: 19.2% adoption.)
