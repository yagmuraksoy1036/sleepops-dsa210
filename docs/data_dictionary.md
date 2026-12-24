# Data Dictionary

For this project, I'm using my own sleep records, university timetable, exam dates and Screen Time data.

Since all of this information comes from different places, I thought it would be easier to list the variables first before combining everything and starting the analysis in Python.

| Variable | Description | Unit |
|---|---|---|
| date | Date of my sleep record | YYYY-MM-DD |
| sleep_start | Time I went to sleep | HH:MM |
| wake_time | Time I woke up | HH:MM |
| sleep_duration | Time between going to sleep and waking up | Minutes |
| weekday | Day of the week | Monday–Sunday |
| first_class_time | When my first class starts that day | HH:MM |
| exam_next_day | If I have an exam the following day | 0 or 1 |
| days_to_exam | How many days until my next exam | Days |
| screen_time | Total time spent on my phone that day, if available | Minutes |
| tiktok_usage | Time spent on TikTok that day, if available | Minutes |

## Notes About My Data

I chose September 28, 2026 as my starting date because that's when the fall semester started and I got back into my university routine.

I have been using my iPhone to track when I go to sleep and when I wake up.I usually update it right before I go to bed and when I wake up so the times should be pretty close to when I actually sleep.

In going over my sleep records I saw that I had multiple entries for a date.Rather than count them twice I decided to use the last entry shown for those dates.

There are also some days where I forgot to record my sleep. I don't want to make up any values for those days,so I'll just leave them as missing in my dataset.

The Screen Time data is a little different. Right now, most of what I have is weekly summaries, while my sleep records are daily. I'm not sure yet how much of it I'll be able to use,so I'll look that once I start working with everything in Python.


## New Variables — December Update

I decided to include quizzes as well because I realized that not every exam or quiz requires the same amount of preparation. I want to keep track of which ones I actually studied for.

| Variable | Description | Unit |
|---|---|---|
| assessment_date | Date of the exam or quiz | YYYY-MM-DD |
| assessment_type | Whether it's an exam or quiz | Exam / Quiz |
| assessment_time | Time the exam or quiz starts | HH:MM |
| studied_for_assessment | Whether I studied for it | Yes / No / Unknown |
| preparation_date | Date I studied for it, if I remember | YYYY-MM-DD |
| weekly_screen_time | Total phone usage for that week | Minutes |
| weekly_tiktok_usage | Total TikTok usage for that week | Minutes |
| weekly_instagram_usage | Total Instagram usage for that week | Minutes |

## Additional Notes

I have a quiz every Friday at 11:20 AM but I don't usually study for it.I also had another quiz on December 1 at 4:40 PM, which I studied for on November 30 at night.I thought it would be better to include this difference instead of treating every quiz the same way.

I collected three more weeks of Screen Time data in December. Since these are weekly totals,I'll keep them in a separate table rather than using the same numbers for each day.

I also need to be careful with the sleep dates because some of my records go past midnight.I'll check the dates and times before matching them with my class schedule and exams.


---

## Final Dataset Structure — December 2026

I organized my data into four CSV files. I kept them separately because sleep records, class schedules, exams, and screen time were collected from different sources.

### 1. Sleep Records — `sleep_raw.csv`

This is the main dataset. It currently contains 72 records, covering September 28 to December 24, 2026.

| Column | Description |
|---|---|
| `record_date` | Date shown in my iPhone sleep record, in DD.MM.YYYY format |
| `sleep_start` | Recorded bedtime in HH:MM format |
| `wake_time` | Recorded wake-up time in HH:MM format |

In Python, I calculate `sleep_hours` from the difference between wake-up time and bedtime. I use modulo 24 to handle sleep intervals that cross midnight.

These values describe recorded time intervals, not the exact amount of time I was asleep.

There are 16 dates without records. I left these dates missing instead of estimating sleep durations.

### 2. Class Schedule — `weekday_schedule.csv`

This file contains my regular weekly class schedule.

| Column | Description |
|---|---|
| `weekday` | Day of the week |
| `first_class_time` | Starting time of my first scheduled class |
| `regular_quiz_time` | Time of my regular Friday quiz, when applicable |

I used `first_class_time` to divide weekdays into two groups:

- **Early:** First class at 08:40 or 09:40
- **Later:** First class at 10:40

Weekends were not included in this class-time comparison.

The schedule describes planned class times, not confirmed attendance. I also need to check whether the same schedule applied throughout the entire data collection period.

### 3. Academic Events — `academic_events.csv`

This file contains the exams and quizzes I recorded during the semester.

| Column | Description |
|---|---|
| `assessment_date` | Date of an exam or quiz |
| `course` | Course associated with the assessment |
| `assessment_type` | Exam or quiz |
| `assessment_time` | Scheduled assessment time, if known |
| `studied` | Whether I recorded preparing for the assessment |
| `preparation_date` | Date of preparation, when known |

The current Python analysis uses `assessment_date` to identify assessment days.

The `studied` and `preparation_date` columns are included for documentation but are not yet used in the statistical comparisons. Unknown information is kept as unknown instead of being guessed.

### 4. Weekly Screen Time — `weekly_screen_time.csv`

I collected this information from my iPhone Screen Time summaries.

| Column | Description |
|---|---|
| `week_start` | Monday of the recorded week |
| `total_min` | Total weekly screen time in minutes |
| `tiktok_min` | Weekly TikTok usage in minutes |
| `instagram_min` | Weekly Instagram usage in minutes |

There are eight complete weeks in the current analysis, from October 26 to December 20, 2026.

I converted total screen time from minutes to hours and compared it with average recorded sleep duration for the same week.

I did not divide weekly phone usage into artificial daily values.

### 5. Variables Created in Python

| Variable | How I use it |
|---|---|
| `date` | Converted version of the recorded date |
| `weekday` | Day name obtained from the date |
| `sleep_hours` | Duration between recorded bedtime and wake-up time |
| `class_group` | Early, Later, or No class |
| `assessment_day` | Whether the date matches a recorded assessment |
| `week_start` | Monday used to group sleep records by week |
| `avg_sleep` | Average sleep duration among available records in a week |
| `nights` | Number of sleep records available for that week |
| `screen_hours` | Total weekly screen time converted to hours |
| `has_class` | Whether a scheduled class exists on that weekday |
| `early_class` | Whether the first scheduled class is at 08:40 or 09:40 |
| `weekend` | Whether the date falls on Saturday or Sunday |

### 6. Data Notes

One important detail is that I need to confirm whether the dates displayed in my iPhone sleep history represent the bedtime date or the wake-up date. This matters when connecting sleep to classes and exams.

Also, the sleep observations come from one person over time, so they are not independent samples from different students.

I am keeping the original personal CSV and Excel files locally rather than uploading them to my public GitHub repository. The repository currently documents the dataset structure and analysis methods, but the original results cannot be reproduced externally without access to the underlying data.
