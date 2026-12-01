# Project 01 Summary: Exploratory Data Analysis on Titanic

An exploratory data analysis was performed on the Titanic dataset (891 passenger records) using Python and Pandas to identify key statistical factors associated with passenger survival.

## Data Cleaning Decisions
* **Age (Grouped Median Imputation):** 177 missing values were filled using the median age grouped by passenger class (`pclass`) and gender (`sex`) to preserve demographic patterns without distortion from outliers.
* **Embarked (Mode Imputation):** 2 missing values in `embarked` and `embark_town` were filled with the most frequent port (`S` - Southampton).
* **Deck (Dropped):** Over 77% (688 out of 891) of values in `deck` were missing, so the column was dropped rather than imputing unreliable data.
* **Duplicates & Types:** Checked duplicate rows (`df.duplicated().sum()`) and converted categorical text columns into Pandas `category` dtypes.

## Key Statistical Findings
1. **Gender & Survival:** Women survived at a rate of **74.20%**, compared with **18.89%** for men.
2. **Ticket Class & Survival:** Passengers in 1st class had a **62.96%** survival rate, compared to **47.28%** in 2nd class and **24.24%** in 3rd class.
3. **Age & Survival:** Children (ages 0–12) had the highest survival rate among all age brackets at **57.97%**, whereas seniors (ages 60+) had the lowest at **22.73%**.
