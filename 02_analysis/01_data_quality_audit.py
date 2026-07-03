# ======================================================
# EMPLOYEE TRAINING & WORKFORCE ANALYTICS
# PHASE 1: DATA QUALITY AUDIT
# ======================================================

import pandas as pd

# LOAD DATA
# ======================================================

file_path = r"C:\DA projects\07_Employee_Training_Workforce_Analytics\01_data\raw\employee_training_analytics_raw.xlsx"
employees = pd.read_excel(file_path, sheet_name="employees")
training = pd.read_excel(file_path, sheet_name="training_records")
courses = pd.read_excel(file_path, sheet_name="course_catalog")
performance = pd.read_excel(file_path, sheet_name="performance_reviews")


# ======================================================
# BASIC INFORMATION
# ======================================================

print("\n" + "=" * 60)
print("DATASET OVERVIEW")
print("=" * 60)

datasets = {
    "Employees": employees,
    "Training Records": training,
    "Course Catalog": courses,
    "Performance Reviews": performance
}

for name, df in datasets.items():

    print(f"\n{name}")
    print("-" * 40)

    print(f"Rows    : {df.shape[0]}")
    print(f"Columns : {df.shape[1]}")


# ======================================================
# EMPLOYEE DATA AUDIT
# ======================================================

print("\n" + "=" * 60)
print("EMPLOYEE MASTER AUDIT")
print("=" * 60)

duplicate_emp = employees["employee_id"].duplicated().sum()

missing_departments = employees["department"].isnull().sum()

missing_managers = employees["manager_id"].isnull().sum()

invalid_age_exp = employees[
    employees["experience_years"] > employees["age"] - 18
].shape[0]


print(f"Duplicate Employee IDs     : {duplicate_emp}")
print(f"Missing Departments        : {missing_departments}")
print(f"Missing Manager IDs        : {missing_managers}")
print(f"Invalid Age-Experience Mix : {invalid_age_exp}")


# ======================================================
# TRAINING DATA AUDIT
# ======================================================

print("\n" + "=" * 60)
print("TRAINING RECORDS AUDIT")
print("=" * 60)

invalid_completion = (
    training["completion_pct"] > 100
).sum()

negative_hours = (
    training["training_hours"] < 0
).sum()


duplicate_training = training.duplicated(
    subset=["employee_id", "course_id"]
).sum()


completed_without_date = training[
    (training["completion_status"] == "Completed")
    &
    (training["completion_date"].isnull())
].shape[0]


print(f"Completion % > 100         : {invalid_completion}")
print(f"Negative Training Hours    : {negative_hours}")
print(f"Duplicate Registrations    : {duplicate_training}")
print(f"Completed Without Date     : {completed_without_date}")


# ======================================================
# PERFORMANCE AUDIT
# ======================================================

print("\n" + "=" * 60)
print("PERFORMANCE REVIEW AUDIT")
print("=" * 60)

missing_scores = performance[
    "performance_after"
].isnull().sum()


invalid_scores = performance[
    (performance["performance_before"] > 5)
    |
    (performance["performance_after"] > 5)
].shape[0]


performance_drop = performance[
    performance["performance_after"]
    <
    performance["performance_before"]
].shape[0]


print(f"Missing Performance Scores : {missing_scores}")
print(f"Invalid Ratings (>5)       : {invalid_scores}")
print(f"Performance Decline Cases  : {performance_drop}")


# ======================================================
# OVERALL DATA QUALITY REPORT
# ======================================================

print("\n" + "=" * 60)
print("DATA QUALITY SUMMARY")
print("=" * 60)

total_issues = (
    duplicate_emp
    + missing_departments
    + invalid_completion
    + negative_hours
    + duplicate_training
    + completed_without_date
    + missing_scores
)

print(f"Total Issues Identified : {total_issues}")

if total_issues > 0:
    print("\nSTATUS : CLEANING REQUIRED")
else:
    print("\nSTATUS : DATA READY FOR ANALYSIS")

print("=" * 60)

print("\nINFORMATIONAL FINDINGS")
print("-" * 40)

print(f"Missing Manager IDs        : {missing_managers}")
print(f"Performance Decline Cases  : {performance_drop}")