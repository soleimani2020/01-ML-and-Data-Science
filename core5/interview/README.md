# Interview Preparation

Data science interview questions in two parts: **statistics and data analysis** (concepts with model answers) and **coding** (LeetCode problems in pandas and SQL).

## 1. Statistics and Data Analysis

| Topic | Notebook | PDF | Online version |
| --- | --- | --- | --- |
| Exploratory Statistics | [Notebook](Statistics_and_Data_Analysis/01_Exploratory_statistics_heart.ipynb) | [PDF](Statistics_and_Data_Analysis/01_Exploratory_Statistics_50_Interview_Questions.pdf) | [Read online](https://claude.ai/artifact/1nUc8TUP4bmuQwGdcPACzN#daddc9bd-2bbe.mc0rfr0t44v.8879) |
| Categorical Variables | [Notebook](Statistics_and_Data_Analysis/02_Categorical_Variables_50_Interview_Questions.ipynb) | [PDF](Statistics_and_Data_Analysis/02_Categorical_Variables_50_Interview_Questions.pdf) | [Read online](https://claude.ai/artifact/4dhsKPEV9XuZd6FQcFwgGw#86a0e9be-faa8.m121354g4w1.9738) |
| T-Test | [Notebook](Statistics_and_Data_Analysis/03_T_Test.ipynb) | [PDF](Statistics_and_Data_Analysis/03_T_Test.pdf) | [Read online](https://claude.ai/artifact/WK3h8RnjqzYRfeZekfYP6s#d6a07105-6b33) |
| Statistical Tests (Pearson, ANOVA, Chi-square) | [Notebook](Statistics_and_Data_Analysis/04_Statistical_tests.ipynb) | [PDF](Statistics_and_Data_Analysis/04_Statistical_tests.pdf) | [Read online](https://claude.ai/artifact/JXgbp7JNZLL69peHNfWRUw#7aa29845-edb0.mwwx21a5937.5531) |
| Hypothesis Tests (t-test, Pearson, ANOVA, Chi-square) | – | – | [Read online](https://claude.ai/artifact/SNdyTxRQ4JrWaufSaAQwZo#fa42a31f-fda2.mx3dzx4jnrk.10274) |
| Data Quality | – | – | [Read online](https://claude.ai/artifact/KgqYq8QEXL4mU8RVm8eXQA#e9d6c8f5-0684.mt92aer7trh.64831) |

## 2. Coding: LeetCode in pandas and SQL

Each problem has a tested pandas solution, a SQL version, an animation and a narrated video. [Open the folder](LeetCode_pandas/)


| LeetCode | Problem | Key idea |
| --- | --- | --- |
| 175 | [Combine Two Tables](LeetCode_pandas/01-combine-two-tables/) | Left join |
| 176 | [Second Highest Salary](LeetCode_pandas/17-second-highest-salary/) | Remove duplicates, sort, take position 1 |
| 178 | [Rank Scores](LeetCode_pandas/02-rank-scores/) | Dense ranking |
| 180 | [Consecutive Numbers](LeetCode_pandas/18-consecutive-numbers/) | Compare rows with `shift` |
| 181 | [Employees Earning More Than Their Managers](LeetCode_pandas/03-employees-earning-more-than-managers/) | Self join |
| 182 | [Duplicate Emails](LeetCode_pandas/04-duplicate-emails/) | Group and count |
| 183 | [Customers Who Never Order](LeetCode_pandas/05-customers-who-never-order/) | Anti join |
| 184 | [Department Highest Salary](LeetCode_pandas/19-department-highest-salary/) | Rank inside each group |
| 196 | [Delete Duplicate Emails](LeetCode_pandas/06-delete-duplicate-emails/) | Sort, then drop duplicates |
| 511 | [Game Play Analysis I](LeetCode_pandas/07-game-play-analysis-1/) | Group and take the minimum |
| 570 | [Managers with at Least 5 Direct Reports](LeetCode_pandas/20-managers-with-5-direct-reports/) | Group, count and merge back |
| 577 | [Employee Bonus](LeetCode_pandas/08-employee-bonus/) | Left join and two conditions |
| 584 | [Find Customer Referee](LeetCode_pandas/10-find-customer-referee/) | "Not equal" and empty values |
| 586 | [Customer Placing the Largest Number of Orders](LeetCode_pandas/11-customer-with-most-orders/) | Count, then compare with the maximum |
| 595 | [Big Countries](LeetCode_pandas/12-big-countries/) | Two conditions with "or" |
| 596 | [Classes With at Least 5 Students](LeetCode_pandas/09-classes-with-at-least-5-students/) | Group, count and filter |
| 607 | [Sales Person](LeetCode_pandas/13-sales-person/) | Find who did it, then exclude them |
| 610 | [Triangle Judgement](LeetCode_pandas/14-triangle-judgement/) | Three conditions and `np.where` |
| 619 | [Biggest Single Number](LeetCode_pandas/15-biggest-single-number/) | Count, keep the ones, take the maximum |
| 620 | [Not Boring Movies](LeetCode_pandas/16-not-boring-movies/) | Odd numbers, "not equal" and sorting |
