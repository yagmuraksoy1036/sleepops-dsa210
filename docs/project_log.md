# Project Log

## Early November 2026 — Choosing My Topic

When I was trying to find a topic for my DSA210 project,I wanted to use something from my own life instead of just finding a dataset online.

I've been tracking my sleep on my iPhone for years but I never actually looked into the data. At first I was thinking about doing something with my Screen Time especially TikTok and Instagram. Then I thought about my class schedule and how different my days are depending on when I have classes.

This semester I'm taking IE305, IE311, IE451, MATH204 and DSA210. Some days I have to wake up pretty early like Wednesdays when my first class starts at 8:40 AM. Other days I can sleep longer. And when exams come up, my schedule gets even more irregular.

I wanted to see if I could actually notice these differences in my sleep records.That's how I ended up choosing this topic.

## Mid-November 2026 — Looking at My Data

I chose September 28, 2026 as the starting date because that's when school started.I have older sleep data too, but I thought it would be easier to start with the fall semester since I already have my class and exam schedules.

I started looking through my iPhone sleep records and checking them against my academic calendar.

November was quite busy with exams. I had IE451, MATH204, IE311, IE305 and DSA210 exams, sometimes pretty close to each other.I also have MATH204 on December 5 and IE311 on December 13.I want to see if there's any difference in how I sleep before these exams compared to other days.

While going through my records I actually noticed that I had more than one entry for some dates.I decided to take the last entry shown for each of those days instead of counting them twice. I also noticed a few missing days that I'll have to keep in mind during the analysis.

I checked my Screen Time as well, but most of the data I currently have is weekly. I'm still not sure how useful it will be when I'm working with daily sleep records.

## November 24, 2026 — Creating My GitHub Repository

I created my GitHub repository to keep my project files together and add my work as I go.

So far I've chosen my topic, collected my initial data and started figuring out how to organize everything.I still need to turn the sleep records into a proper dataset before doing the analysis in Python.

I also have sleep data from the summer. I did an internship for about two months, working from 8 AM to 5 PM and then spent around two and a half weeks in Adana on holiday. My sleep schedule was quite different back then. I might compare these periods later but for now I want to focus on the semester.


## December 14, 2026 — Updating My Data

I went through my iPhone sleep records again and added the entries from November 24 to December 14. I now have records for 64 different dates since the semester started.There are still some missing days and a few repeated entries so I'm using the same method as before and keeping the last entry shown for each date.

I also collected three more weeks of Screen Time data. I have weekly totals for TikTok, Instagram and my overall phone usage but I still don't have all the daily values.I'll keep these separately for now.

I also realized that I should include quizzes in my exam calendar.I have a quiz every Friday at 11:20 AM that I don't usually study for. But on November 30 at night, I studied for another quiz I had on December 1 at 4:40 PM.I think it might be interesting to see if preparing for an assessment makes a difference compared to the ones I don't really study for.

I had my MATH204 exam on December 5 and IE311 on December 13.Now that I have more sleep records from these weeks I want to see if there's any noticeable change around those dates.

## Next Steps

- Put all my sleep records into one dataset and check the missing or repeated entries.
- Calculate my sleep durations and make sure the dates and times are correct.
- Match my sleep records with my class schedule, exams and quizzes.
- Start working with the data in Python and make my first graphs.
- Compare my sleep patterns on different weekdays and before early classes.
- Look at the days around exams and see if there are any differences worth testing.
- Use statistical tests to check the results.
- Try a simple prediction model and compare it with a baseline if I have enough data.
- Add my figures,results and what I learn to GitHub as I continue.


### December 24–25, 2026 — Data Analysis and First Results

I updated my sleep dataset with the latest records and reached 72 observations. I checked for duplicate dates and missing values before continuing the analysis. There were no duplicate dates, but 16 dates were missing, so I decided not to fill them with estimated values.

I first looked at the overall sleep patterns using descriptive statistics and graphs. Then I added my weekly class schedule and exam dates to see whether my academic schedule was related to my sleep duration.

One result that stood out was the difference between early and later class days. My average recorded sleep duration was 8.08 hours on early-class days and 9.19 hours on later-class days. I also compared assessment dates with other days and used Welch's t-tests to explore the differences.

For screen time, I used eight complete weeks of iPhone data. The correlation between weekly screen time and average sleep duration was 0.38. I expected a negative relationship, so this result surprised me a little.

I also tried a simple Linear Regression model to predict sleep duration. I used a chronological train-test split and compared the model with a baseline prediction. The baseline MAE was 0.95 hours, while the regression MAE was 0.96 hours. The model did not perform better than the baseline, but I think this was still useful to see.

Finally, I uploaded the analysis scripts and updated graphs to GitHub and added the results to my README.

I still need to check the date interpretation of my sleep records and make sure my documentation matches the final dataset.
