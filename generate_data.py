import numpy as np
import pandas as pd

# Create a sample messy dataset with missing values and duplicates
data = {
    "age": [25, 30, np.nan, 35, 40, 30, 22, np.nan, 29, 31],
    "salary": [50000, 60000, 55000, np.nan, 80000, 60000, 42000, 65000, np.nan, 72000],
    "gender": [
        "male",
        "female",
        "female",
        "male",
        "male",
        "female",
        "male",
        "female",
        "male",
        "female",
    ],
    "city": [
        "Delhi",
        "Mumbai",
        "Delhi",
        "Bangalore",
        "Mumbai",
        "Mumbai",
        "Delhi",
        "Bangalore",
        "Delhi",
        "Mumbai",
    ],
}

df = pd.DataFrame(data)

# Inject a duplicate row deliberately to test cleaning
df.loc[10] = [25, 50000, "male", "Delhi"]

# Save as dataset.csv
df.to_csv("dataset.csv", index=False)
print("dataset.csv has been created successfully in your folder!")