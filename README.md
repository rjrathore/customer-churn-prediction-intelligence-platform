# Customer Churn Prediction & Intelligence Platform

An AI-powered Customer Churn Prediction and Intelligence Platform built using Python, Django, MySQL/PostgreSQL, Pandas, and Machine Learning.

The platform helps businesses identify customers who are likely to leave their services, analyze customer behavior, segment customers, and manage targeted retention offers.

## 1. Project Overview

Customer churn is a major challenge for subscription-based businesses. Losing existing customers can negatively affect revenue and business growth.

This project uses Machine Learning to predict customer churn probability and classify customers into different risk levels.

It also provides analytics dashboards, customer segmentation, and retention offer management to support data-driven business decisions.

## 2. Project Objectives

- Predict customer churn using Machine Learning.
- Identify high-risk customers.
- Analyze customer behavior and churn patterns.
- Segment customers using K-Means clustering.
- Generate customer retention offers.
- Visualize important business insights through dashboards.
- Export customer reports in CSV format.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Web application framework |
| MySQL/PostgreSQL | Database management |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| Scikit-learn | Machine Learning |
| Matplotlib | Data visualization |
| Bootstrap 5 | Frontend styling |
| Chart.js | Interactive dashboard charts |
| HTML | Web page structure |
| Gunicorn | Production WSGI server |
| Whitenoise | Static file serving |
| dj-database-url | Environment-based database configuration |

## 4. Machine Learning Models

### Logistic Regression
Used for customer churn prediction.

### Random Forest Classifier
Used as an alternative classification model for performance comparison.

### K-Means Clustering
Used to divide customers into four different customer segments.

Logistic Regression was selected as the final churn prediction model based on the evaluation results.

## 5. Dataset

**Dataset:** IBM Telco Customer Churn Dataset

**Source:** https://www.kaggle.com/datasets/blastchar/telco-customer-churn

- Total customer records: 7,043
- Original dataset columns: 21
- Target variable: Churn

## 6. Key Features

1. Customer Data Management
2. Exploratory Data Analysis (EDA)
3. Data Preprocessing
4. Machine Learning Model Training
5. Individual Customer Churn Prediction
6. Churn Analytics Dashboard
7. Customer Segmentation using K-Means
8. Customer Segmentation Dashboard
9. AI-Based Retention Offer Generation
10. Retention Offer Status Management
11. Customer Details Dashboard
12. Advanced Customer Search and Filters
13. AI Risk-Level Classification
14. Churn Probability Sorting
15. CSV Report Export
16. Manual Customer Churn Prediction
17. Customer Dashboard Pagination
18. Render and Environment-Based Deployment Support

## 7. Churn Prediction Performance

The following results were obtained during model evaluation:

| Metric | Logistic Regression | Random Forest |
|---|---:|---:|
| Accuracy | 73.81% | 76.44% |
| Precision | 50.43% | 54.95% |
| Recall | 78.34% | 62.30% |
| F1 Score | 61.36% | 58.40% |
| ROC-AUC | 84.17% | 81.82% |

Logistic Regression was selected based on its F1 score and stronger recall performance.

## 8. Customer Risk Classification

Customers are classified into three risk levels based on predicted churn probability:

- **High Risk:** 70% or above
- **Medium Risk:** 40% to below 70%
- **Low Risk:** Below 40%

## 9. Project Applications

The platform provides the following dashboards:

- Analytics Dashboard
- Customer Management Dashboard
- Customer Details Page
- Customer Segmentation Dashboard
- Retention Management Dashboard
- Individual Churn Prediction Page
- Manual Churn Prediction Page

## 10. Project Structure

```text
customer_churn_project/
│
├── accounts/
├── customers/
├── prediction/
├── segmentation/
├── retention/
├── analytics/
│
├── config/
├── dataset/
├── ml_models/
├── staticfiles/
│
├── manage.py
└── README.md
```

## 11. Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/rjrathore/customer-churn-prediction-intelligence-platform.git
cd customer-churn-prediction-intelligence-platform
```

### Step 2: Create Virtual Environment

```bash
python -m venv venv
```

### Step 3: Activate Virtual Environment

Windows PowerShell:

```powershell
venv\Scripts\Activate.ps1
```

### Step 4: Install Dependencies

Install the project dependencies:

```bash
pip install -r requirements.txt
```

### Step 5: Configure MySQL

Create a MySQL database:

```sql
CREATE DATABASE customer_churn_db;
```

Copy `.env.example` to `.env`, then set the Django secret key and database credentials.
Generate a secret key with:

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Keep `.env` private; it is excluded from Git.

For hosted environments such as Render, set a `DATABASE_URL` instead of using
the local MySQL variables. The application also supports PostgreSQL database
URLs through `dj-database-url`.

Important environment variables:

| Variable | Purpose |
|---|---|
| `DJANGO_SECRET_KEY` | Django secret key |
| `DEBUG` | Set to `False` in production |
| `ALLOWED_HOSTS` | Comma-separated allowed hostnames |
| `DATABASE_URL` | Hosted PostgreSQL/MySQL database URL |
| `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT` | Local MySQL credentials |

### Step 6: Apply Migrations

```bash
python manage.py migrate
```

### Step 7: Run Django Server

```bash
python manage.py runserver
```

Open the application:

```text
http://127.0.0.1:8000/
```

Open the manual prediction page directly at:

```text
http://127.0.0.1:8000/prediction/manual/
```

The customer management dashboard now shows 25 customer records per page and
includes links for existing-customer prediction and manual churn prediction.

**Note:** Configure the dataset, trained model files, database credentials, and required dependencies before running the application.

## 12. Production Deployment

The project includes deployment-ready settings for hosting platforms:

- Uses `DJANGO_SECRET_KEY`, `DEBUG`, `ALLOWED_HOSTS`, and `DATABASE_URL` environment variables.
- Supports database URLs through `dj-database-url`.
- Uses WhiteNoise to serve static files in production.
- Uses Gunicorn as the production WSGI server.
- Includes console error logging for deployed environments.

For Render or another hosted environment:

1. Add the required environment variables from the setup section.
2. Use `pip install -r requirements.txt` as the build command.
3. Run `python manage.py migrate` after deployment or as a release command.
4. Configure the service to run Django with Gunicorn.

Example Gunicorn command:

```bash
gunicorn config.wsgi:application
```

## 13. Future Scope

This project demonstrates a machine-learning-based approach to customer churn analysis and retention management. Its results can help businesses prioritize customer retention efforts.

## 14. Author

Developed as a Python, Django, MySQL/PostgreSQL, and Machine Learning project.