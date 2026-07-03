# ======================================================
# EMPLOYEE TRAINING & WORKFORCE ANALYTICS
# PHASE 2: DATA CLEANING
# ======================================================

import pandas as pd
import os


# ======================================================
# LOAD DATA
# ======================================================

current_dir = os.path.dirname(__file__)

file_path = os.path.join(
    current_dir,
    "..",
    "01_data",
    "raw",
    "employee_training_analytics_raw.xlsx"
)

employees = pd.read_excel(file_path, sheet_name="employees")
training = pd.read_excel(file_path, sheet_name="training_records")
courses = pd.read_excel(file_path, sheet_name="course_catalog")
performance = pd.read_excel(file_path, sheet_name="performance_reviews")


print("\n" + "=" * 60)
print("STARTING DATA CLEANING")
print("=" * 60)


# ======================================================
# 1. EMPLOYEE MASTER CLEANING
# ======================================================

print("\n[EMPLOYEES]")

# Remove duplicate employee records
before = employees.shape[0]

employees = employees.drop_duplicates(subset="employee_id")

after = employees.shape[0]

print(f"Removed duplicate employees : {before - after}")


# Standardize department names
dept_mapping = {
    "IT": "Information Technology",
    "I.T.": "Information Technology",
    "Info Tech": "Information Technology"
}

employees["department"] = employees["department"].replace(dept_mapping)

print("Department names standardized.")


# Fill missing departments
employees["department"] = employees["department"].fillna("Unknown")

print("Missing departments filled with 'Unknown'.")


# ======================================================
# 2. TRAINING RECORDS CLEANING
# ======================================================

print("\n[TRAINING RECORDS]")


# Fix completion percentage > 100
invalid_completion = (training["completion_pct"] > 100).sum()

training.loc[
    training["completion_pct"] > 100,
    "completion_pct"
] = 100

print(f"Corrected completion percentage records : {invalid_completion}")


# Fix negative training hours using course catalog
training = training.merge(
    courses[["course_id", "duration_hours"]],
    on="course_id",
    how="left"
)

negative_hours = (training["training_hours"] < 0).sum()

training.loc[
    training["training_hours"] < 0,
    "training_hours"
] = training["duration_hours"]

training.drop(columns="duration_hours", inplace=True)

print(f"Corrected negative training hours : {negative_hours}")


# Remove exact duplicate training registrations
before = training.shape[0]

training = training.drop_duplicates()

after = training.shape[0]

print(f"Removed duplicate training rows : {before - after}")


# Convert dates
date_columns = [
    "enrollment_date",
    "completion_date"
]

for col in date_columns:
    training[col] = pd.to_datetime(training[col])


employees["joining_date"] = pd.to_datetime(
    employees["joining_date"]
)

print("Date columns converted successfully.")


# ======================================================
# 3. PERFORMANCE DATA CLEANING
# ======================================================

print("\n[PERFORMANCE REVIEWS]")

# Keep missing scores for later investigation
missing_scores = performance[
    "performance_after"
].isnull().sum()

print(
    f"Missing performance scores retained : {missing_scores}"
)


# ======================================================
# FINAL SHAPES
# ======================================================

print("\n" + "=" * 60)
print("FINAL DATASET SHAPES")
print("=" * 60)

print(f"Employees           : {employees.shape}")
print(f"Training Records    : {training.shape}")
print(f"Course Catalog      : {courses.shape}")
print(f"Performance Reviews : {performance.shape}")


# ======================================================
# EXPORT CLEANED DATA
# ======================================================

output_path = os.path.join(
    current_dir,
    "..",
    "01_data",
    "processed",
    "employee_training_analytics_cleaned.xlsx"
)

with pd.ExcelWriter(output_path) as writer:

    employees.to_excel(
        writer,
        sheet_name="employees",
        index=False
    )

    training.to_excel(
        writer,
        sheet_name="training_records",
        index=False
    )

    courses.to_excel(
        writer,
        sheet_name="course_catalog",
        index=False
    )

    performance.to_excel(
        writer,
        sheet_name="performance_reviews",
        index=False
    )


print("\nCleaned dataset exported successfully.")
print(output_path)