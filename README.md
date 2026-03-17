# Recruitment Funnel Efficiency Tracker
**Diagnostic Analytics · Power BI · DAX · Python**

> *Inspired by Unilever's AI recruitment transformation, which reduced time-to-hire by 75% and cut screening costs by over $1 million annually.*

---

## What This Project Is

Most recruitment dashboards tell you how many people you hired. This one tells you where you're losing them — and whether the channels you're spending on are actually the ones delivering.

The analysis applies Unilever's recruitment funnel logic to a simulated 800-vacancy dataset, segmented by job family, location, and sourcing channel. Every stage from sourcing through offer acceptance is tracked. The result is a dashboard built for one purpose: helping a TA team make better decisions about where to invest recruiting budget.

---

## Key Findings

**1. Employee referrals are your most efficient channel — and your most underfunded one.**

Referrals generated **38% of all hires** but received only **12% of the sourcing budget**. They also produced time-to-hire that was **2× faster than job boards**. That gap between output and investment is not a coincidence — it is a resourcing decision that is quietly costing the business time and money.

**2. Job boards receive the largest share of budget but deliver the weakest return.**

Job boards consumed **35% of sourcing spend** but delivered only **15% of hires**. Their average time-to-fill was 41 days, against 21 days for referrals. The funnel efficiency — applications to accepted offer — was the lowest of any channel in the dataset.

**3. Offer acceptance rates reveal where the problem is not in the funnel.**

Across channels, offer acceptance rates held consistently above 80%. The attrition is happening upstream: at CV screening and first interview. That means the bottleneck is filter quality, not offer competitiveness.

**4. Cost-per-hire divergence is substantial but not always visible.**

Recruitment agencies averaged **$4,300 per hire**. Employee referrals averaged **$930**. On a 300-hire year, that difference represents over **$1 million in recruiting spend** — the same order of magnitude as Unilever's savings from AI screening.

---

## Dataset

| Attribute       | Detail                                                          |
|-----------------|-----------------------------------------------------------------|
| Vacancies       | 800 simulated, 87% fill rate                                    |
| Sourcing channels | Job Boards, Employee Referral, LinkedIn, Company Website, Recruitment Agency, Headhunter |
| Job families    | Engineering, Sales, Operations, Finance, Marketing, HR & People, Technology |
| Locations       | Lagos, Abuja, Port Harcourt, Kano, Ibadan, London (Remote), Accra |
| Funnel stages   | Applications → CV Screen → Phone Screen → 1st Interview → Assessment → Final Interview → Offer Made → Offer Accepted |
| Time metrics    | Days to fill, days to first screen, days to phone screen, days to offer |
| Cost metrics    | Cost per hire (USD), sourcing budget share (%)                  |
| Period          | Q1 2024 – Q2 2025                                               |

Sourcing channel conversion rates, volumes, and time distributions are calibrated to reflect realistic enterprise recruitment dynamics, with referrals intentionally over-delivering relative to their budget allocation.

---

## Dashboard Structure

### Page 1 — Funnel Overview
Full-width waterfall chart showing candidate drop-off at every stage. Filterable by job family, location, and sourcing channel. The drop-off point at CV screening is the most common pinch point across channels.

### Page 2 — Sourcing Channel Analysis
The core analytical view. Three panels:
- **Hire share vs budget share** — bubble chart showing the misalignment between where money goes and where hires come from
- **Time-to-fill by channel** — horizontal bar chart, benchmarked against the job boards baseline
- **Channel Quality Index** — composite score weighting funnel efficiency (40%), offer acceptance (30%), and speed (30%)

### Page 3 — Stage Conversion Deep-Dive
Conversion rates at every stage, broken down by channel and job family. Useful for diagnosing whether low conversion is universal or concentrated in a specific segment.

### Page 4 — Cost Intelligence
Cost-per-hire by channel with ROI gap analysis (hiring output relative to budget allocation). Includes quarterly trend line to show whether cost efficiency is improving.

### Page 5 — Time Series
Quarter-over-quarter trend for key metrics: time-to-fill, hires per quarter, offer acceptance rate. Identifies seasonal patterns and process improvements over time.

---

## File Structure

```
recruitment-funnel-efficiency-tracker/
│
├── README.md                          ← This file
├── generate_data.py                   ← Synthetic dataset generator (Python)
├── dax_measures.dax                   ← All Power BI DAX measures
├── data/
│   ├── recruitment_funnel_data.csv    ← 800 vacancies, full funnel data
│   └── sourcing_channel_summary.csv   ← Aggregated channel metrics
└── dashboard/
    └── RecruitmentFunnelTracker.pbix  ← Power BI report file
```

To regenerate the dataset:

```bash
pip install pandas numpy
python generate_data.py
```

---

## DAX Architecture

The measures are organised into eight sections:

| Section | Focus |
|---------|-------|
| 1. Volume | Vacancy counts, fill rates, total hires |
| 2. Funnel Conversion | Stage-by-stage pass rates |
| 3. Time-to-Fill | Speed metrics, channel benchmarking, slow-channel flags |
| 4. Cost Efficiency | Cost per hire, total spend, hires per $1K |
| 5. Budget vs Outcome | Hire share vs budget share, ROI gap labels |
| 6. Channel Quality Index | Composite score with normalised sub-scores |
| 7. Period Comparison | Quarter-over-quarter trend flags |
| 8. Tooltip / Display | Formatted labels for report UI |

The `Time to Fill vs Job Boards Label` measure is specifically designed to anchor the "2× faster" narrative to job boards as the comparison baseline, consistent with how Unilever framed their own results.

---

## Design Decisions

**Why use job boards as the baseline for time-to-fill benchmarking?**
Because it is the most widely used channel and the one receiving the largest budget share. Benchmarking everything else against job boards makes the efficiency gap immediately legible to a non-technical HR audience.

**Why is offer acceptance excluded from the Channel Quality Index as a negative factor?**
Offer acceptance is relatively consistent across channels (80–92%). Including it with full weight would compress the index without adding useful differentiation. It is retained as a standalone metric but given less index weight than funnel efficiency and speed.

**Why simulate vacancies at the job-family level rather than role level?**
Job-family segmentation mirrors the level at which TA leaders typically manage headcount plans and sourcing budgets. Role-level simulation would introduce noise without proportional analytical value for the dashboard's intended audience.

---

## Case Basis

> **Unilever AI Recruitment Transformation (2018)**
> Unilever deployed an AI-assisted recruitment process that screened video interviews and gamified assessments before any human review. This reduced time-to-hire by **75%**, cut recruiter screening hours by **over 50,000 per year**, and saved **more than $1 million annually** in screening costs — while increasing candidate diversity. The recruiter's role shifted from screening to selecting and advising.
>
> Source: [Unilever News, 2018](https://www.unilever.com/news/news-search/2018/unilever-finds-ai-can-help-find-the-best-employees/) · Harvard Business School case documentation

The specific funnel logic in this project — tracking candidate drop-off at every stage and quantifying channel efficiency — applies that same thinking to a mid-scale dataset accessible to any HR analytics team.

---

## Tools

| Tool | Purpose |
|------|---------|
| Python (pandas, numpy) | Synthetic data generation |
| Power BI Desktop | Dashboard and visual analytics |
| DAX | All calculated measures and KPIs |

---

## Author

**Oluwatobi (Tobi) Abanishe**
HR Business Analyst · People Analytics · Business Intelligence

[LinkedIn](https://linkedin.com/in/oluwatobiabanishe) · [GitHub](https://github.com/TobiAbanishe) · [Portfolio](https://tobiabanishe.github.io)
