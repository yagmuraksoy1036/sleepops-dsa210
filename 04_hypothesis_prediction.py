#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Dec 25 01:03:52 2026

@author: yagmuraksoy
"""


import pandas as pd
from scipy import stats
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
import matplotlib.pyplot as plt

sleep = pd.read_csv("sleep_raw.csv", sep=None, engine="python",
                    encoding="utf-8-sig")
classes = pd.read_csv("weekday_schedule.csv", sep=None, engine="python",
                      encoding="utf-8-sig")
exams = pd.read_csv("academic_events.csv", sep=None, engine="python",
                    encoding="utf-8-sig")

sleep["date"] = pd.to_datetime(sleep["record_date"], format="%d.%m.%Y")
exams["date"] = pd.to_datetime(exams["assessment_date"], format="%d.%m.%Y")
start = pd.to_timedelta(sleep["sleep_start"] + ":00")
wake = pd.to_timedelta(sleep["wake_time"] + ":00")
sleep["sleep_hours"] = ((wake - start).dt.total_seconds() / 3600) % 24

sleep["weekday"] = sleep["date"].dt.day_name()
df = sleep.merge(classes, on="weekday", how="left")
df = df.sort_values("date")
df["has_class"] = df["first_class_time"].notna().astype(int)
df["early_class"] = df["first_class_time"].isin(["08:40", "09:40"]).astype(int)
df["assessment_day"] = df["date"].isin(exams["date"]).astype(int)
df["weekend"] = (df["date"].dt.weekday >= 5).astype(int)

school = df[df["has_class"] == 1]
early = school[school["early_class"] == 1]["sleep_hours"]
later = school[school["early_class"] == 0]["sleep_hours"]
print("Early class mean:", round(early.mean(), 2))
print("Later class mean:", round(later.mean(), 2))
print("Class comparison p-value:",
      stats.ttest_ind(early, later, equal_var=False).pvalue)

exam = df[df["assessment_day"] == 1]["sleep_hours"]
normal = df[df["assessment_day"] == 0]["sleep_hours"]

print("\nAssessment day mean:", round(exam.mean(), 2))
print("Other days mean:", round(normal.mean(), 2))
print("Assessment comparison p-value:",
      stats.ttest_ind(exam, normal, equal_var=False).pvalue)

features = ["has_class", "early_class", "assessment_day", "weekend"]
cut = int(len(df) * 0.8)
train = df.iloc[:cut]
test = df.iloc[cut:]
model = LinearRegression()
model.fit(train[features], train["sleep_hours"])

prediction = model.predict(test[features])
baseline = [train["sleep_hours"].mean()] * len(test)
print("\nPrediction results:")
print("Baseline MAE:",
      round(mean_absolute_error(test["sleep_hours"], baseline), 2))
print("Regression MAE:",
      round(mean_absolute_error(test["sleep_hours"], prediction), 2))

plt.figure(figsize=(10, 4))
plt.plot(test["date"], test["sleep_hours"], marker="o", label="Actual")
plt.plot(test["date"], prediction, marker="o", label="Predicted")
plt.title("Sleep Duration: Actual vs Predicted")
plt.ylabel("Hours")
plt.xticks(rotation=45)
plt.legend()
plt.tight_layout()
plt.savefig("prediction_comparison.png")
plt.show()
