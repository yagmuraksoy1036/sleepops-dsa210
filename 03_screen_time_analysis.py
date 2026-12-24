#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Dec 25 00:02:15 2026

@author: yagmuraksoy
"""


import pandas as pd
import matplotlib.pyplot as plt

sleep = pd.read_csv("sleep_raw.csv", sep=None, engine="python",
                    encoding="utf-8-sig")
screen = pd.read_csv("weekly_screen_time.csv", sep=None, engine="python",
                     encoding="utf-8-sig")

sleep.columns = sleep.columns.str.strip()
screen.columns = screen.columns.str.strip()
sleep["date"] = pd.to_datetime(sleep["record_date"], format="%d.%m.%Y")

start = pd.to_timedelta(sleep["sleep_start"] + ":00")
wake = pd.to_timedelta(sleep["wake_time"] + ":00")

sleep["sleep_hours"] = ((wake - start).dt.total_seconds() / 3600) % 24

sleep["week_start"] = sleep["date"] - pd.to_timedelta(
    sleep["date"].dt.weekday, unit="D"
)

weekly_sleep = sleep.groupby("week_start")["sleep_hours"].agg(
    avg_sleep="mean", nights="count"
).reset_index()
screen["week_start"] = pd.to_datetime(
    screen["week_start"], format="%d.%m.%Y"
)
screen["screen_hours"] = screen["total_min"] / 60
weekly = screen.merge(weekly_sleep, on="week_start", how="left")

print(weekly[["week_start", "screen_hours", "avg_sleep", "nights"]].round(2))
print("Correlation:",
      round(weekly["screen_hours"].corr(weekly["avg_sleep"]), 2))

weekly.to_csv("weekly_comparison.csv", index=False)

plt.figure(figsize=(7, 4))
plt.scatter(weekly["screen_hours"], weekly["avg_sleep"])
plt.xlabel("Weekly Screen Time (hours)")
plt.ylabel("Average Sleep Interval (hours)")
plt.title("Weekly Screen Time vs Sleep Duration")
plt.tight_layout()
plt.savefig("weekly_screen_sleep.png")
plt.show()
