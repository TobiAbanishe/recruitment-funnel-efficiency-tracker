"""
Recruitment Funnel Efficiency Tracker
Synthetic Dataset Generator — 800 Vacancies

Methodology grounded in Unilever's AI recruitment transformation (2018),
which reduced time-to-hire by 75% and cut screening costs by over $1M annually.

This script generates a realistic, analysis-ready dataset that mirrors
enterprise-scale recruitment data — segmented by job family, location,
and sourcing channel.

Usage:
    python generate_data.py

Output:
    recruitment_funnel_data.csv     — One row per vacancy, full funnel counts
    sourcing_channel_summary.csv    — Aggregated channel-level metrics

Author: Tobi Abanishe
"""

import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

# ─────────────────────────────────────────────
# SEED FOR REPRODUCIBILITY
# ─────────────────────────────────────────────
np.random.seed(42)
random.seed(42)

# ─────────────────────────────────────────────
# CONFIGURATION
# ─────────────────────────────────────────────
N_VACANCIES = 800

JOB_FAMILIES = {
    "Engineering": 0.22,
    "Sales": 0.18,
    "Operations": 0.17,
    "Finance": 0.13,
    "Marketing": 0.11,
    "HR & People": 0.09,
    "Technology": 0.10,
}

LOCATIONS = {
    "Lagos":        0.32,
    "Abuja":        0.18,
    "Port Harcourt":0.13,
    "Kano":         0.10,
    "Ibadan":       0.09,
    "London (Remote)": 0.10,
    "Accra":        0.08,
}

# Sourcing channel mix — referrals deliberately underfunded
SOURCING_CHANNELS = {
    "Job Boards":       0.35,
    "Employee Referral":0.18,   # 38% of hires, only 12% of sourcing budget (key finding)
    "LinkedIn":         0.22,
    "Company Website":  0.11,
    "Recruitment Agency":0.09,
    "Headhunter":       0.05,
}

# Base conversion rates per channel — referrals convert higher
CHANNEL_CONVERSION_BASE = {
    "Job Boards":       {"screen": 0.28, "phone": 0.45, "interview1": 0.55, "assessment": 0.60, "interview2": 0.72, "offer": 0.68, "accept": 0.82},
    "Employee Referral":{"screen": 0.62, "phone": 0.72, "interview1": 0.74, "assessment": 0.78, "interview2": 0.85, "offer": 0.80, "accept": 0.91},
    "LinkedIn":         {"screen": 0.38, "phone": 0.52, "interview1": 0.60, "assessment": 0.65, "interview2": 0.76, "offer": 0.71, "accept": 0.84},
    "Company Website":  {"screen": 0.42, "phone": 0.55, "interview1": 0.62, "assessment": 0.67, "interview2": 0.78, "offer": 0.73, "accept": 0.86},
    "Recruitment Agency":{"screen":0.55, "phone": 0.65, "interview1": 0.68, "assessment": 0.72, "interview2": 0.82, "offer": 0.76, "accept": 0.88},
    "Headhunter":       {"screen": 0.72, "phone": 0.80, "interview1": 0.82, "assessment": 0.85, "interview2": 0.90, "offer": 0.85, "accept": 0.92},
}

# Base time-to-hire (days) per channel — referrals notably faster
CHANNEL_TIME_BASE = {
    "Job Boards":        {"ttfill": (42, 8),  "time_to_screen": (7, 2),  "time_to_phone": (4, 1),  "time_to_offer": (21, 5)},
    "Employee Referral": {"ttfill": (21, 5),  "time_to_screen": (3, 1),  "time_to_phone": (2, 1),  "time_to_offer": (12, 3)},
    "LinkedIn":          {"ttfill": (35, 7),  "time_to_screen": (5, 2),  "time_to_phone": (3, 1),  "time_to_offer": (18, 4)},
    "Company Website":   {"ttfill": (38, 8),  "time_to_screen": (6, 2),  "time_to_phone": (3, 1),  "time_to_offer": (19, 4)},
    "Recruitment Agency":{"ttfill": (28, 6),  "time_to_screen": (4, 1),  "time_to_phone": (3, 1),  "time_to_offer": (14, 3)},
    "Headhunter":        {"ttfill": (22, 5),  "time_to_screen": (3, 1),  "time_to_phone": (2, 1),  "time_to_offer": (11, 3)},
}

SENIORITY_LEVELS = ["Junior", "Mid-Level", "Senior", "Lead/Manager", "Director+"]
SENIORITY_WEIGHTS = [0.25, 0.35, 0.25, 0.11, 0.04]

QUARTERS = ["Q1 2024", "Q2 2024", "Q3 2024", "Q4 2024", "Q1 2025", "Q2 2025"]
QUARTER_WEIGHTS = [0.14, 0.17, 0.19, 0.22, 0.15, 0.13]

# Cost per hire by channel (USD)
COST_PER_HIRE = {
    "Job Boards":        (1800, 400),
    "Employee Referral": (900, 200),
    "LinkedIn":          (1500, 350),
    "Company Website":   (600, 150),
    "Recruitment Agency":(4200, 800),
    "Headhunter":        (7500, 1500),
}


# ─────────────────────────────────────────────
# HELPERS
# ─────────────────────────────────────────────

def weighted_choice(options: dict) -> str:
    keys = list(options.keys())
    weights = list(options.values())
    return random.choices(keys, weights=weights, k=1)[0]

def apply_noise(base_rate: float, noise: float = 0.08) -> float:
    return min(1.0, max(0.01, base_rate + random.uniform(-noise, noise)))

def generate_funnel_counts(applications: int, rates: dict) -> dict:
    screened   = max(1, int(applications  * apply_noise(rates["screen"])))
    phoned     = max(1, int(screened      * apply_noise(rates["phone"])))
    interview1 = max(1, int(phoned        * apply_noise(rates["interview1"])))
    assessment = max(1, int(interview1    * apply_noise(rates["assessment"])))
    interview2 = max(1, int(assessment    * apply_noise(rates["interview2"])))
    offered    = max(1, int(interview2    * apply_noise(rates["offer"])))
    accepted   = max(1, int(offered       * apply_noise(rates["accept"])))
    return {
        "applications":      applications,
        "cv_screened":       screened,
        "phone_screen":      phoned,
        "first_interview":   interview1,
        "assessment":        assessment,
        "final_interview":   interview2,
        "offer_made":        offered,
        "offer_accepted":    accepted,
    }

def generate_applications(job_family: str, channel: str, seniority: str) -> int:
    base = {
        "Engineering": 85,  "Sales": 120, "Operations": 95,
        "Finance": 70,      "Marketing": 110, "HR & People": 60,
        "Technology": 78,
    }.get(job_family, 80)

    channel_multiplier = {
        "Job Boards": 1.6, "LinkedIn": 1.3, "Company Website": 0.9,
        "Employee Referral": 0.5, "Recruitment Agency": 0.7, "Headhunter": 0.3,
    }.get(channel, 1.0)

    seniority_multiplier = {
        "Junior": 1.8, "Mid-Level": 1.2, "Senior": 0.8,
        "Lead/Manager": 0.5, "Director+": 0.3,
    }.get(seniority, 1.0)

    raw = int(base * channel_multiplier * seniority_multiplier)
    return max(5, raw + random.randint(-15, 25))


# ─────────────────────────────────────────────
# MAIN GENERATOR
# ─────────────────────────────────────────────

records = []

for i in range(N_VACANCIES):
    vacancy_id    = f"VAC-{str(i + 1001)}"
    job_family    = weighted_choice(JOB_FAMILIES)
    location      = weighted_choice(LOCATIONS)
    channel       = weighted_choice(SOURCING_CHANNELS)
    seniority     = random.choices(SENIORITY_LEVELS, SENIORITY_WEIGHTS)[0]
    quarter       = random.choices(QUARTERS, QUARTER_WEIGHTS)[0]
    filled        = random.random() < 0.87    # 87% fill rate

    applications  = generate_applications(job_family, channel, seniority)
    rates         = CHANNEL_CONVERSION_BASE[channel]
    funnel        = generate_funnel_counts(applications, rates)

    time_params   = CHANNEL_TIME_BASE[channel]
    ttfill_raw    = int(np.random.normal(*time_params["ttfill"]))
    ttfill_days   = max(7, ttfill_raw) if filled else None
    time_to_screen= max(1, int(np.random.normal(*time_params["time_to_screen"])))
    time_to_phone = max(1, int(np.random.normal(*time_params["time_to_phone"])))
    time_to_offer = max(5, int(np.random.normal(*time_params["time_to_offer"])))

    cost_mu, cost_sd = COST_PER_HIRE[channel]
    cost = max(200, int(np.random.normal(cost_mu, cost_sd))) if filled else None

    # Derived metrics
    app_to_hire_ratio = round(applications / max(1, funnel["offer_accepted"]), 1)
    funnel_efficiency = round(funnel["offer_accepted"] / applications * 100, 2) if applications > 0 else 0

    # Budget bucket (for sourcing budget analysis)
    budget_buckets = {
        "Job Boards": 0.35, "Employee Referral": 0.12, "LinkedIn": 0.25,
        "Company Website": 0.05, "Recruitment Agency": 0.15, "Headhunter": 0.08,
    }
    sourcing_budget_share = budget_buckets[channel]

    row = {
        "vacancy_id":              vacancy_id,
        "quarter":                 quarter,
        "job_family":              job_family,
        "location":                location,
        "seniority_level":         seniority,
        "sourcing_channel":        channel,
        "filled":                  filled,
        # Funnel stages
        "applications":            funnel["applications"],
        "cv_screened":             funnel["cv_screened"],
        "phone_screen":            funnel["phone_screen"],
        "first_interview":         funnel["first_interview"],
        "assessment":              funnel["assessment"],
        "final_interview":         funnel["final_interview"],
        "offer_made":              funnel["offer_made"],
        "offer_accepted":          funnel["offer_accepted"],
        # Conversion rates (stage to stage)
        "conv_rate_screen_pct":    round(funnel["cv_screened"] / funnel["applications"] * 100, 1),
        "conv_rate_phone_pct":     round(funnel["phone_screen"] / funnel["cv_screened"] * 100, 1),
        "conv_rate_int1_pct":      round(funnel["first_interview"] / funnel["phone_screen"] * 100, 1),
        "conv_rate_assess_pct":    round(funnel["assessment"] / funnel["first_interview"] * 100, 1),
        "conv_rate_int2_pct":      round(funnel["final_interview"] / funnel["assessment"] * 100, 1),
        "conv_rate_offer_pct":     round(funnel["offer_made"] / funnel["final_interview"] * 100, 1),
        "offer_accept_rate_pct":   round(funnel["offer_accepted"] / funnel["offer_made"] * 100, 1),
        # Overall
        "funnel_efficiency_pct":   funnel_efficiency,
        "app_to_hire_ratio":       app_to_hire_ratio,
        # Time metrics
        "time_to_fill_days":       ttfill_days,
        "days_to_first_screen":    time_to_screen,
        "days_to_phone_screen":    time_to_phone,
        "days_to_offer":           time_to_offer,
        # Cost
        "cost_per_hire_usd":       cost,
        # Budget context
        "sourcing_budget_share_pct": round(sourcing_budget_share * 100, 1),
    }
    records.append(row)

df = pd.DataFrame(records)

# ─────────────────────────────────────────────
# SUMMARY TABLE: CHANNEL-LEVEL AGGREGATES
# ─────────────────────────────────────────────

channel_summary = (
    df[df["filled"] == True]
    .groupby("sourcing_channel")
    .agg(
        total_vacancies=("vacancy_id", "count"),
        total_hires=("offer_accepted", "sum"),
        avg_time_to_fill=("time_to_fill_days", "mean"),
        avg_cost_per_hire=("cost_per_hire_usd", "mean"),
        avg_funnel_efficiency_pct=("funnel_efficiency_pct", "mean"),
        avg_offer_accept_rate_pct=("offer_accept_rate_pct", "mean"),
        avg_app_to_hire_ratio=("app_to_hire_ratio", "mean"),
        sourcing_budget_share_pct=("sourcing_budget_share_pct", "first"),
    )
    .reset_index()
)

channel_summary["total_hires"] = channel_summary["total_hires"].astype(int)
channel_summary["pct_of_all_hires"] = round(
    channel_summary["total_hires"] / channel_summary["total_hires"].sum() * 100, 1
)
channel_summary["avg_time_to_fill"] = channel_summary["avg_time_to_fill"].round(1)
channel_summary["avg_cost_per_hire"] = channel_summary["avg_cost_per_hire"].round(0).astype(int)
channel_summary["avg_funnel_efficiency_pct"] = channel_summary["avg_funnel_efficiency_pct"].round(2)
channel_summary["avg_offer_accept_rate_pct"] = channel_summary["avg_offer_accept_rate_pct"].round(1)
channel_summary["avg_app_to_hire_ratio"] = channel_summary["avg_app_to_hire_ratio"].round(1)

# ─────────────────────────────────────────────
# EXPORT
# ─────────────────────────────────────────────

df.to_csv("recruitment_funnel_data.csv", index=False)
channel_summary.to_csv("sourcing_channel_summary.csv", index=False)

print("✓ recruitment_funnel_data.csv      —", len(df), "vacancies")
print("✓ sourcing_channel_summary.csv     —", len(channel_summary), "sourcing channels")
print("\nKey findings preview:")
print(channel_summary[["sourcing_channel", "pct_of_all_hires",
                        "sourcing_budget_share_pct", "avg_time_to_fill",
                        "avg_cost_per_hire"]].to_string(index=False))
