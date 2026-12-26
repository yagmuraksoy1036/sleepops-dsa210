# SleepOps

### Exploring the Association Between Sleep, University Timetable and Screen Time


## Project Overview

SleepOps is my DSA210 project, where I wanted to understand how my university schedule, exams, and phone usage might be related to my sleeping habits.

For this project, I worked with 72 sleep records from Fall 2026, together with my class schedule, exam dates, and eight weeks of iPhone Screen Time data.

One thing that stood out to me was that I slept around 67 minutes less on days when I had early classes. I also expected higher screen time to be linked to less sleep, but my data actually showed a small positive correlation.

I also tried using Linear Regression to predict my sleep duration and compared it with a simple baseline. The regression model didn't perform better, which made me realize that having more variables doesn't always lead to better predictions.

I included my analysis, graphs, and results below.

The full analysis, graphs, and results are included below.

## Project Background

I've been tracking my sleep on my iPhone for years but I never really thought of analyzing it until this semester.

As an Industrial Engineering student at Sabancı University,my weekly schedule isn't consistent. On Wednesdays, for example, I have a class at 8:40 AM, but on other days I don't need to be up nearly as early. Things get even less predictable around midterms, when I sometimes have several exams within the same week.

I started wondering whether these changes actually make a difference in my sleep patterns.I already had years of sleep records so instead of collecting an entirely new dataset,I wanted to see what I could learn from the information I'd been recording all along.

I am looking at my sleep data in relation to my university timetable,exam dates and phone usage for my DSA210 project. I'm also interested in seeing if my sleep patterns change with my school responsibilities or if they are pretty much the same no matter what my schedule is.

## Research Questions

There are a few things I want to figure out:

1. **Early classes:** Is my recorded sleep duration shorter on days when my first class starts early?
2. **Exams and quizzes:** Do I sleep less on assessment dates compared to other days?
3. **Screen time:** Is there a relationship between my weekly phone usage and average sleep duration?

I'm also interested in trying a simple prediction model to see how much of my sleep timing can be explained by my academic schedule.

These are patterns I'm hoping to investigate,rather than assumptions I'm trying to prove.

## The Data

I'm working with four sources of information:

- **Sleep records:** I've been recording when I go to sleep and when I wake up through my iPhone's sleep settings.I update these manually, so the times are based on my own records rather than measurements from a smartwatch.
- **University timetable:** My weekly class schedule, including the starting times of my classes.
- **Exam calendar:** The dates of my midterms and finals, which I'll use to identify exam-related periods.
- **Screen Time:** My iPhone usage statistics, including apps like TikTok and Instagram.Most of the information I currently have is in weekly summaries so I need to look more into it when comparing it with daily sleep records.

For the main analysis, I start with September 28, 2026, when the fall semester started. I also have older sleep records, including times when I was working full-time during the summer which I might look at separately if they add something useful to the analysis.

## My Approach

The first problem is getting the data into a format that I can actually use. I was looking at my sleep history and noticed missing dates and some days with more than one entry. For now, I’ve opted to use the most recent entry listed for each date, and keep a list of the duplications so I can look them up if I need to.

Once I get my dataset organized I want to begin with an exploratory data analysis to get a better picture of my sleeping habits through the semester. I’ll look at variation across weekdays, compare nites before early classes to other nights and look at what happens around exams.

After that, I'll use statistical tests to check whether the differences I observe are meaningful.If I have enough usable data,I'd also like to try a few basic prediction methods and compare them against a simple baseline.

Since this is personal, observational data, I won't be able to say that an exam or an app directly caused a change in my sleep.The goal is to understand the patterns in my own records and see how much information they actually contain.

## Current Progress

I've collected my initial sleep records, class timetable,exam dates, and the Screen Time summaries available on my phone.

I organized my data into separate CSV files and checked for missing dates and duplicates before starting the analysis.

I completed the exploratory analysis, compared sleep with my class schedule and screen time, and tested a simple prediction model. I added the Python scripts, graphs, and results to this repository.

## December 14, 2026 — Data Update

I went through my iPhone sleep records again and collected the entries from November 24 to December 14. With these new records,I now have sleep data for 64 different dates since the semester started. There are still some missing days and I noticed a couple of dates with more than one entry again.

I also checked my Screen Time and saved three more weekly summaries. My phone usage seems to change quite a bit from week to week but I'm still not sure how much of it I can use with my daily sleep data.

I had my MATH204 exam on December 5 and IE311 on December 13, so I'm especially curious about the days around those exams.I want to see if my sleep schedule was actually different or if it just felt that way because I was busy.

I also thought it would make sense to include quizzes in my academic calendar. I have a quiz every Friday at 11:20 AM, but I don't usually study for those. On December 1, I had another quiz at 4:40 PM that I actually studied for on November 30 at night. I think it might be interesting to see if there's any difference between assessments I prepare for and the ones I don't really study for.

I organized these records into CSV files and analyzed them in Python. The results are presented below.

---

## Results and Discussion

### Sleep Patterns

I analyzed 72 sleep records from September 28 to December 24, 2026. The average recorded sleep interval was 8.74 hours, and the shortest one was 4 hours. There were 16 missing dates, which I decided to leave as missing rather than fill with estimated values.

I also noticed differences between weekdays. Wednesday had the lowest average (7.22 hours), while Sunday had the highest (10.17 hours).

![Sleep Distribution](sleep_distribution.png)

![Average Sleep by Weekday](sleep_by_weekday.png)

### Academic Schedule

One of my main questions was whether earlier classes were associated with shorter sleep.

| First Class | Records | Average Duration |
|---|---:|---:|
| Early (08:40 or 09:40) | 35 | 8.08 hours |
| Later (10:40) | 23 | 9.19 hours |

The difference was around 67 minutes. An exploratory Welch's t-test gave a p-value of 0.0005.

This was the strongest difference I observed, although it does not mean that early classes directly caused shorter sleep.

![Class Schedule Comparison](class_comparison.png)

### Exams and Quizzes

I also compared sleep intervals on assessment dates and other dates.

| Day Type | Records | Average Duration |
|---|---:|---:|
| Assessment dates | 5 | 8.07 hours |
| Other dates | 67 | 8.79 hours |

The difference was about 43 minutes, but the p-value was 0.0847. This was above the 0.05 significance level. With only five matching assessment records, I would not draw a strong conclusion from this result.

![Assessment Comparison](assessment_comparison.png)

### Screen Time

For this part, I used eight complete weeks of iPhone Screen Time data.

The Pearson correlation between total weekly screen time and average recorded sleep duration was **0.38**.

I expected the relationship to be negative, but the result was actually positive. This does not mean that using my phone more improves my sleep. Weekly averages cannot tell me what happened immediately before bedtime, and eight weeks is a small sample.

![Screen Time and Sleep](weekly_screen_sleep.png)

### Prediction

I wanted to see whether basic academic schedule information could help predict sleep duration.

I used Linear Regression with class schedule, assessment dates, and weekend information. I trained the model on the earlier 80% of records and tested it on the remaining 20%.

I also compared it with a simple baseline that always predicts the average sleep duration in the training data.

| Model | Test MAE |
|---|---:|
| Mean Baseline | 0.95 hours |
| Linear Regression | 0.96 hours |

The regression model performed slightly worse than the baseline. I think this is an important result because it shows that building a model does not automatically mean making better predictions.

### Limitations and What I Learned

My project is based on one person's records, so the findings cannot be generalized to all university students. The sleep values come from recorded bed and wake times, not actual sleep measurements from a wearable device.

Some dates are missing, and screen time is recorded weekly rather than daily. The academic comparisons also depend on matching the recorded dates to the correct nights, which needs further verification.

Since the observations come from the same person over time, the independence assumption of the t-tests may not fully hold. I therefore treat the statistical tests as exploratory.
One thing I learned from this project is that the results do not always match what I expect. For example, I thought more screen time would mean less sleep, but my data did not show that. My regression model also did not perform better than the simple baseline. These results made me realize that checking and explaining the data is just as important as building the model.


---

## How to Run the Project

I used Python 3.12 and Spyder for this project. The main libraries are pandas, matplotlib, scipy, and scikit-learn.

To install the libraries, run:

```bash
pip install -r requirements.txt
```

The analysis uses four CSV files:

- `sleep_raw.csv`
- `weekday_schedule.csv`
- `academic_events.csv`
- `weekly_screen_time.csv`

I keep these files locally because they contain personal information. They are not included in the public repository.

If the required CSV files are available, they should be placed in the same folder as the Python scripts. The scripts can then be run in this order:

```bash
python 01_sleep_eda.py
python 02_academic_analysis.py
python 03_screen_time_analysis.py
python 04_hypothesis_prediction.py
```

The first script explores my sleep records. The second compares sleep with my academic schedule, and the third looks at weekly screen time. The last script includes hypothesis tests and a simple prediction model.

The scripts save graphs and summary tables as output files. Since the original personal data is not public, the exact numerical results cannot currently be reproduced by someone downloading only this repository.
