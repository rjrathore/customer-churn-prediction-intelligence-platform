
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from customers.models import Customer


# Fetch customer data from MySQL
customers = Customer.objects.all().values()

df = pd.DataFrame(list(customers))

print("\n========== DATASET OVERVIEW ==========")

print("Total customers:", len(df))

print("\nFirst 5 records:")
print(df.head())

print("\nDataset information:")
print(df.info())

print("\n========== CHURN ANALYSIS ==========")

print("\nChurn distribution:")
print(df["churn"].value_counts())

print("\nChurn percentage:")
print(df["churn"].value_counts(normalize=True) * 100)

print("\n========== CONTRACT ANALYSIS ==========")

print(
    df.groupby("contract")["churn"]
    .mean()
    .sort_values(ascending=False) * 100
)

print("\n========== TENURE ANALYSIS ==========")

print(
    df.groupby("churn")["tenure"]
    .mean()
)

# Visualization 1: Churn distribution
sns.countplot(data=df, x="churn")
plt.title("Customer Churn Distribution")
plt.xlabel("Churn")
plt.ylabel("Number of Customers")
plt.savefig("churn_distribution.png")
plt.show()

# Visualization 2: Churn by contract
sns.barplot(data=df, x="contract", y="churn")
plt.title("Churn Rate by Contract Type")
plt.xlabel("Contract Type")
plt.ylabel("Churn Rate")
plt.savefig("churn_by_contract.png")
plt.show()

print("\nEDA completed successfully!")
