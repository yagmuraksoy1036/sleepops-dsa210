#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Dec 14 18:10:05 2026

@author: yagmuraksoy
"""



import pandas as pd
import matplotlib.pyplot as plt

sleep = pd.read_csv("sleep_raw.csv", sep=";")
classes = pd.read_csv("weekday_schedule.csv", sep=None, engine="python",
                      encoding="utf-8-sig")
exams = pd.read_csv("academic_events.csv", sep=None, engine="python",
                    encoding="utf-8-sig")
sleep["date"] = pd.to_datetime(sleep["record_date"], format="%d.%m.%Y")
start = pd.to_timedelta(sleep["sleep_start"] + ":00")
wake = pd.to_timedelta(sleep["wake_time"] + ":00")

sleep["sleep_hours"] = ((wake - start).dt.total_seconds() / 3600) % 24
sleep["weekday"] = sleep["date"].dt.day_name()
df = sleep.merge(classes, on="weekday", how="left")



df["class_hour"] = pd.to_numeric(
    df["first_class_time"].astype("string").str[:2],
    errors="coerce"
)

df["class_group"] = "Later"
df.loc[df["class_hour"] <= 9, "class_group"] = "Early"
df.loc[df["class_hour"].isna(), "class_group"] = "No class"
school = df[df["class_group"] != "No class"]
class_result = school.groupby("class_group")["sleep_hours"].agg(
    ["count", "mean", "median"]
).round(2)

print("Sleep and class schedule:")
print(class_result)

class_result.to_csv("class_summary.csv")
plt.figure(figsize=(7, 4))
plt.bar(class_result.index, class_result["mean"])
plt.title("Sleep Duration and Class Start Time")
plt.ylabel("Average Recorded Sleep (hours)")
plt.tight_layout()
plt.savefig("class_comparison.png")
plt.show()

exams["date"] = pd.to_datetime(
    exams["assessment_date"], format="%d.%m.%Y"
)

df["assessment_day"] = df["date"].isin(exams["date"])
exam_result = df.groupby("assessment_day")["sleep_hours"].agg(
    ["count", "mean", "median"]
).round(2)

print("\nSleep and exams:")
print(exam_result)

exam_result.to_csv("assessment_summary.csv")
plt.figure(figsize=(7, 4))
plt.bar(["Other days", "Assessment days"],
        exam_result.reindex([False, True])["mean"])
plt.title("Sleep Duration on Assessment Dates")
plt.ylabel("Average Recorded Sleep (hours)")
plt.tight_layout()
plt.savefig("assessment_comparison.png")
plt.show()
