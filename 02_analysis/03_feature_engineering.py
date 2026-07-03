# ======================================================
# EMPLOYEE TRAINING & WORKFORCE ANALYTICS
# PHASE 3: FEATURE ENGINEERING
# ======================================================

import pandas as pd
import os


# ======================================================
# LOAD CLEANED DATA
# ======================================================

current_dir = os.path.dirname(__file__)

file_path = os.path.join(
    current_dir,
    "..",
    "01_data",
    "processed",
    "employee_training_analytics_cleaned.xlsx"
)

employees = pd.read_excel(file_path, sheet_name="employees")
training = pd.read_excel(file_path, sheet_name="training_records")
courses = pd.read_excel(file_path, sheet_name="course_catalog")
performance = pd.read_excel(file_path, sheet_name="performance_reviews")

# ======================================================
# EXPERIENCE CATEGORY
# ======================================================

def experience_group(years):

    if years <= 2:
        return "Fresher"

    elif years <= 7:
        return "Mid-Level"

    elif years <= 15:
        return "Senior"

    else:
        return "Leadership"


employees["experience_category"] = (
    employees["experience_years"]
    .apply(experience_group)
)

# ======================================================
# AGE GROUPS
# ======================================================

age_bins = [20, 30, 40, 50, 65]

age_labels = [
    "20-29",
    "30-39",
    "40-49",
    "50+"
]

employees["age_group"] = pd.cut(
    employees["age"],
    bins=age_bins,
    labels=age_labels,
    right=False
)

# ======================================================
# TRAINING COMPLETION TIME
# ======================================================

training["enrollment_date"] = pd.to_datetime(
    training["enrollment_date"]
)

training["completion_date"] = pd.to_datetime(
    training["completion_date"]
)

training["completion_days"] = (
    training["completion_date"]
    -
    training["enrollment_date"]
).dt.days

# ======================================================
# TRAINING LOAD
# ======================================================

training_count = (
    training
    .groupby("employee_id")
    .size()
    .reset_index(name="training_count")
)

employees = employees.merge(
    training_count,
    on="employee_id",
    how="left"
)

def training_load(x):
    
    if x == 1:
        return "Low"

    elif x == 2:
        return "Medium"

    else:
        return "High"


employees["training_load"] = (
    employees["training_count"]
    .apply(training_load)
)

# ======================================================
# PERFORMANCE IMPROVEMENT
# ======================================================

performance["performance_change"] = (

    performance["performance_after"]

    -

    performance["performance_before"]

)
def improvement_category(change):
    
    if pd.isna(change):
        return "Unknown"

    elif change < 0:
        return "Declined"

    elif change == 0:
        return "No Change"

    elif change <= 0.5:
        return "Improved"

    else:
        return "Highly Improved"


performance["improvement_category"] = (

    performance["performance_change"]

    .apply(improvement_category)

)
# ======================================================
# SAVE FEATURE-ENGINEERED DATA
# ======================================================

output_path = os.path.join(
    current_dir,
    "..",
    "01_data",
    "processed",
    "employee_training_analytics_featured.xlsx"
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

print("\nFeature engineering completed successfully.")
