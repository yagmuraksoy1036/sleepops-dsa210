
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("sleep_raw.csv", sep=";")

df["date"] = pd.to_datetime(df["record_date"], format="%d.%m.%Y")

start = pd.to_datetime(df["sleep_start"], format="%H:%M")
wake = pd.to_datetime(df["wake_time"], format="%H:%M")

df["sleep_hours"] = ((wake - start).dt.total_seconds() / 3600) % 24
df["weekday"] = df["date"].dt.day_name()

df = df.sort_values("date")

print("Total records:", len(df))
print("Duplicate dates:", df["date"].duplicated().sum())

all_dates = pd.date_range(df["date"].min(), df["date"].max())
missing = all_dates.difference(df["date"])

print("Missing dates:", len(missing))
print(missing.strftime("%d.%m.%Y").tolist())

print("\nSleep statistics:")
print(df["sleep_hours"].describe().round(2))

print("\nFive shortest sleep records:")
print(df.nsmallest(5, "sleep_hours")[["record_date", "sleep_hours"]])

plt.figure(figsize=(10, 4))
plt.scatter(df["date"], df["sleep_hours"])
plt.title("My Sleep Duration During Fall 2026")
plt.xlabel("Date")
plt.ylabel("Sleep Duration (hours)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("sleep_over_time.png")
plt.show()

plt.figure(figsize=(7, 4))
plt.hist(df["sleep_hours"], bins=8)
plt.title("Distribution of My Sleep Duration")
plt.xlabel("Sleep Duration (hours)")
plt.ylabel("Number of Records")
plt.tight_layout()
plt.savefig("sleep_distribution.png")
plt.show()

days = ["Monday", "Tuesday", "Wednesday", "Thursday",
        "Friday", "Saturday", "Sunday"]

average = df.groupby("weekday")["sleep_hours"].mean().reindex(days)

print("\nAverage sleep by weekday:")
print(average.round(2))

plt.figure(figsize=(9, 4))
plt.bar(days, average)
plt.title("Average Sleep Duration by Weekday")
plt.ylabel("Average Sleep Duration (hours)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("sleep_by_weekday.png")
plt.show()
