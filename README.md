# Exploratory Data Analysis (EDA) on Titanic Dataset

A complete beginner-to-intermediate Data Science & AI project analyzing passenger survival patterns on the RMS Titanic using Python and Pandas.

## Project Structure

```text
titanic-eda-project/
├── notebooks/
│   └── titanic_eda.ipynb        # Executed Jupyter Notebook with full analysis & outputs
├── src/
│   └── analysis.py              # Standalone Python script version of the EDA
├── summary.md                   # Concise written summary of key findings for submission
├── requirements.txt             # Required Python packages
└── README.md                    # Project documentation and setup instructions
```

## Research Questions
1. **Gender & Survival:** Did female passengers have a higher survival rate compared to male passengers?
2. **Ticket Class & Survival:** Did travelling in a higher passenger class (1st, 2nd, or 3rd) significantly impact the chances of survival?
3. **Age & Survival:** How did a passenger's age group (children, teens, adults, middle-aged, seniors) relate to their likelihood of surviving?

## Key Findings
* **Gender:** Female passengers survived at a rate of **74.20%**, whereas male passengers had a survival rate of only **18.89%**.
* **Ticket Class:** **62.96%** of 1st-class passengers survived, compared to **47.28%** in 2nd class and **24.24%** in 3rd class.
* **Age Group:** Children (ages 0–12) had the highest survival rate at **57.97%**, while seniors (ages 60+) had the lowest survival rate at **22.73%**.

## Setup & Usage

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the Jupyter Notebook:**
   ```bash
   jupyter notebook notebooks/titanic_eda.ipynb
   ```

3. **Or run the standalone script:**
   ```bash
   python src/analysis.py
   ```
