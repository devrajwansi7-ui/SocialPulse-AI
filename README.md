# SocialPulse AI
### An Intelligent Social Media Trend Prediction and Analytics System Using Machine Learning

## 1. Project Overview

SocialPulse AI is a machine learning-based system designed to analyse historical YouTube engagement data and predict whether a trending video is likely to experience unusually high popularity growth over the next 24 hours.

The project combines data engineering, exploratory data analysis, machine learning, explainable AI and interactive visualisation to support data-driven social media analytics.

## 2. Business Problem

Social media trends change rapidly, making it difficult for content creators and digital marketers to identify content with potential for future growth.

SocialPulse AI aims to address this challenge by analysing historical engagement patterns and predicting future popularity growth using machine learning.

## 3. Project Objectives

- Analyse historical YouTube trending data.
- Clean and preprocess the dataset.
- Perform exploratory data analysis.
- Engineer historical engagement features.
- Develop and compare machine learning models.
- Evaluate prediction performance.
- Apply SHAP for model explainability.
- Develop an interactive Streamlit dashboard.
- Provide insights to support social media decisions.

## 4. Dataset

**Dataset:** YouTube Trending Videos Time-Series Dataset (2019–2020).

The dataset contains historical observations of trending YouTube videos, including views, likes, dislikes, comments and trending dates.

The project focuses on predicting popularity growth among videos represented in the dataset, rather than predicting the success of all newly uploaded videos.

## 5. Research Question

Can historical social media engagement patterns predict whether a trending YouTube video will experience unusually high popularity growth over the next 24 hours?

## 6. Methodology

The project follows these stages:

1. Data collection and loading.
2. Data cleaning and preprocessing.
3. Exploratory Data Analysis (EDA).
4. Historical engagement feature engineering.
5. Chronological training, validation and testing.
6. Machine learning model development.
7. Model comparison and evaluation.
8. Explainable AI using SHAP.
9. Interactive dashboard development.

## 7. Machine Learning Models

The planned models include:

- Baseline Model
- Logistic Regression
- Random Forest
- XGBoost

Evaluation metrics include Accuracy, Precision, Recall, F1-score, PR-AUC and Confusion Matrix.

The final model and performance results will be added after evaluation.

## 8. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming |
| Google Colab | Development |
| Pandas and NumPy | Data processing |
| Matplotlib and Seaborn | Visualisation |
| Scikit-learn | Machine learning |
| XGBoost | Predictive modelling |
| SHAP | Explainable AI |
| Streamlit | Interactive dashboard |
| GitHub | Version control |

## 9. System Architecture

```text
YouTube Dataset
      |
Data Preprocessing
      |
Exploratory Analysis
      |
Feature Engineering
      |
Chronological Data Split
      |
Machine Learning
      |
Model Evaluation
      |
SHAP Explainability
      |
Streamlit Dashboard
      |
Trend Predictions
```

## 10. Business Value

SocialPulse AI aims to support:

- Content creators in understanding engagement patterns.
- Digital marketers in content planning.
- Social media analysts in identifying popularity trends.
- Businesses in making data-driven social media decisions.

## 11. Limitations and Future Work

The dataset focuses on videos already observed on YouTube's trending list. Predictions are estimates and cannot guarantee future popularity.

Future improvements may include real-time data integration, additional social media platforms, advanced time-series forecasting and additional engagement features.

## 12. Project Information

**Module:** M516 – Business Project in Big Data and AI

**Student:** [sachin]

**Student ID:** [GH1045604]

**GitHub:** https://github.com/devrajwansi7-ui/SocialPulse-AI

**Final Report:** 

The final project report for SocialPulse AI is included in this repository.
It documents the business problem, project objectives, dataset, system architecture, data preparation, feature engineering, machine learning methodology, model evaluation, results, challenges, limitations and future improvements.

**Project Demonstration Video:**(https://drive.google.com/file/d/1BPwcf10JYoWMMiEqMI2EUfJF0Cv8B72U/view?usp=sharing)].


## 13. Conclusion

SocialPulse AI demonstrates how machine learning and historical engagement analytics can be combined to investigate future social media popularity growth and support data-driven decision-making.
