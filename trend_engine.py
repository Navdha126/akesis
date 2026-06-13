# trend_engine.py — directional trend analysis
# A rising distress trajectory increases the trend signal (more concern);
# a falling trajectory decreases it (improvement). 0.5 = stable.
import numpy as np


def calculate_slope(values):
    days = np.arange(len(values))
    slope = np.polyfit(days, values, 1)[0]
    return slope


def trend_score(values):
    # Need at least 2 points to have a direction
    if len(values) < 2:
        return 0.5

    slope = calculate_slope(values)

    # Map slope onto [0,1] centered at 0.5 (stable).
    # Scale factor controls sensitivity; clamp to keep within range.
    scaled = 0.5 + (slope * 2.5)
    return round(min(max(scaled, 0), 1), 3)


def overall_trend(psych_list, phys_list, behav_list):
    psych_trend = trend_score(psych_list)
    phys_trend = trend_score(phys_list)
    behav_trend = trend_score(behav_list)

    final_trend = (
        0.4 * psych_trend +
        0.3 * phys_trend +
        0.3 * behav_trend
    )

    return round(final_trend, 3)