import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# ======================================================
# LEARNING TO LEAD:
# WORKFORCE LEARNING INTELLIGENCE &
# TRAINING EFFECTIVENESS ANALYTICS
#
# PHASE 4: BUSINESS ANALYSIS
# ======================================================

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os


# ======================================================
# LOAD FEATURE-ENGINEERED DATA
# ======================================================

current_dir = os.path.dirname(__file__)

file_path = os.path.join(
    current_dir,
    "..",
    "01_data",
    "processed",
    "employee_training_analytics_featured.xlsx"
)

employees = pd.read_excel(file_path, sheet_name="employees")
training = pd.read_excel(file_path, sheet_name="training_records")
courses = pd.read_excel(file_path, sheet_name="course_catalog")
performance = pd.read_excel(file_path, sheet_name="performance_reviews")

viz_path = os.path.join(
    current_dir,
    "..",
    "03_visualizations"
)

os.makedirs(viz_path, exist_ok=True)


# ======================================================
# SECTION 1:
# WORKFORCE LEARNING PARTICIPATION
# ======================================================

print("\n" + "=" * 60)
print("SECTION 1: WORKFORCE LEARNING PARTICIPATION")
print("=" * 60)


# ------------------------------------------------------
# Chart 1:
# Department Participation Ranking
# ------------------------------------------------------

department_training = (

    employees
    .groupby("department")["training_count"]
    .mean()

)

print("\nTraining Participation By Department:\n")
print(department_training)


plt.figure(figsize=(10, 6))

department_training.plot(kind="barh")

plt.title(
    "Department Participation in Learning Programs"
)

plt.xlabel("Total Training Enrollments")
plt.ylabel("Department")

plt.tight_layout()

plt.savefig(
    os.path.join(
        viz_path,
        "01_department_participation.png"
    )
)

plt.show()


# ------------------------------------------------------
# Chart 2:
# Experience Category vs Learning Load
# ------------------------------------------------------

experience_learning = pd.crosstab(
    employees["experience_category"],
    employees["training_load"]
)

print("Experience vs Learning Load:")
print(experience_learning)

plt.figure(figsize=(9, 6))

experience_learning.plot(
    kind="bar",
    stacked=True
)

plt.title(
    "Learning Engagement Across Experience Levels"
)

plt.xlabel("Experience Category")
plt.ylabel("Number of Employees")

plt.legend(title="Training Load")

plt.tight_layout()

plt.savefig(
    os.path.join(
        viz_path,
        "02_experience_vs_learning_load.png"
    )
)

plt.show()



# ======================================================
# SECTION 2:
# COMPLETION INTELLIGENCE
# ======================================================

print("\n" + "=" * 60)
print("SECTION 2: TRAINING COMPLETION INTELLIGENCE")
print("=" * 60)


# ------------------------------------------------------
# Chart 3:
# Department Completion Heatmap
# ------------------------------------------------------

training_dept = training.merge(

    employees[
        ["employee_id", "department"]
    ],

    on="employee_id",
    how="left"

)


completion_table = pd.crosstab(

    training_dept["department"],
    training_dept["completion_status"],
    normalize="index"

) * 100


print("\nCompletion Rate By Department:\n")
print(completion_table.round(2))


plt.figure(figsize=(10, 6))

sns.heatmap(

    completion_table,

    annot=True,

    fmt=".1f",

    cmap="YlGnBu"

)

plt.title(
    "Department-wise Training Completion (%)"
)

plt.tight_layout()

plt.savefig(

    os.path.join(
        viz_path,
        "03_department_completion_heatmap.png"
    )

)

plt.show()



# ------------------------------------------------------
# Chart 4:
# Completion Duration Boxplot
# ------------------------------------------------------

training_course = training.merge(

    courses[
        ["course_id", "course_name"]
    ],

    on="course_id",
    how="left"

)


completed_training = training_course[
    training_course["completion_days"].notna()
]


plt.figure(figsize=(12, 6))

sns.boxplot(

    data=completed_training,

    x="course_name",

    y="completion_days"

)

plt.xticks(rotation=30)

plt.title(
    "Training Completion Duration By Program"
)

plt.xlabel("Training Program")
plt.ylabel("Days to Complete")

plt.tight_layout()

plt.savefig(

    os.path.join(
        viz_path,
        "04_completion_duration_boxplot.png"
    )

)

plt.show()



print("\n" + "=" * 60)
print("SECTIONS 1 & 2 COMPLETED SUCCESSFULLY")
print("=" * 60)

# %%
# ======================================================
# SECTION 3:
# TRAINING EFFECTIVENESS ANALYSIS
# ======================================================

print("\n" + "=" * 60)
print("SECTION 3: TRAINING EFFECTIVENESS")
print("=" * 60)


# ------------------------------------------------------
# Merge training and performance data
# ------------------------------------------------------

training_perf = training.merge(

    performance[
        [
            "employee_id",
            "performance_change"
        ]
    ],

    on="employee_id",
    how="left"

)


training_perf = training_perf.merge(

    courses[
        [
            "course_id",
            "course_name"
        ]
    ],

    on="course_id",
    how="left"

)


# ------------------------------------------------------
# Program Effectiveness Metrics
# ------------------------------------------------------

effectiveness = (

    training_perf

    .groupby("course_name")

    .agg(

        completion_rate=(

            "completion_status",

            lambda x:
            (x == "Completed").mean() * 100

        ),

        avg_performance_gain=(

            "performance_change",

            "mean"

        )

    )

    .reset_index()

)


print("\nProgram Effectiveness:\n")

print(effectiveness.round(2))


# ------------------------------------------------------
# Chart 5:
# Program Effectiveness Matrix
# ------------------------------------------------------

plt.figure(figsize=(10, 6))

sns.scatterplot(

    data=effectiveness,

    x="completion_rate",

    y="avg_performance_gain",

    s=300

)


for i in range(len(effectiveness)):

    plt.text(

        effectiveness.loc[i, "completion_rate"] + 0.3,

        effectiveness.loc[i, "avg_performance_gain"],

        effectiveness.loc[i, "course_name"],

        fontsize=8

    )


plt.title(
    "Training Program Effectiveness Matrix"
)

plt.xlabel(
    "Completion Rate (%)"
)

plt.ylabel(
    "Average Performance Improvement"
)

plt.tight_layout()


plt.savefig(

    os.path.join(
        viz_path,
        "05_program_effectiveness_matrix.png"
    )

)

plt.show()

# %%
# ======================================================
# SECTION 4:
# PROMOTION & RETENTION ANALYSIS
# ======================================================

print("\n" + "=" * 60)
print("SECTION 4: PROMOTION & RETENTION")
print("=" * 60)


# ------------------------------------------------------
# Promotion Analysis
# ------------------------------------------------------

promotion_data = training.merge(

    performance[
        [
            "employee_id",
            "promoted"
        ]
    ],

    on="employee_id",
    how="left"

)


promotion_data = promotion_data.merge(

    courses[
        [
            "course_id",
            "course_name"
        ]
    ],

    on="course_id",
    how="left"

)


promotion_rate = (

    promotion_data

    .groupby("course_name")

    ["promoted"]

    .apply(

        lambda x:
        (x == "Yes").mean() * 100

    )

    .sort_values(

        ascending=False

    )

)


print("\nPromotion Rate By Program:\n")

print(promotion_rate.round(2))


# ------------------------------------------------------
# Retention By Training Load
# ------------------------------------------------------

retention_data = employees.merge(

    performance[
        [
            "employee_id",
            "retained"
        ]
    ],

    on="employee_id",
    how="left"

)


retention_rate = (

    retention_data

    .groupby("training_load")

    ["retained"]

    .apply(

        lambda x:
        (x == "Yes").mean() * 100

    )

)


print("\nRetention By Training Load:\n")

print(retention_rate.round(2))


# ------------------------------------------------------
# Save Text Summary
# ------------------------------------------------------

report_path = os.path.join(

    current_dir,

    "..",

    "04_reports",

    "promotion_retention_summary.txt"

)


with open(

    report_path,

    "w",

    encoding="utf-8"

) as f:

    f.write("PROMOTION ANALYSIS\n")
    f.write("=" * 50 + "\n\n")

    f.write(
        promotion_rate.round(2).to_string()
    )

    f.write("\n\n")

    f.write("RETENTION ANALYSIS\n")
    f.write("=" * 50 + "\n\n")

    f.write(
        retention_rate.round(2).to_string()
    )


print(
    "\nPromotion and retention summary saved."
)

# %%
# ======================================================
# SECTION 5:
# DEPARTMENT BENCHMARKING
# ======================================================

print("\n" + "=" * 60)
print("SECTION 5: DEPARTMENT BENCHMARKING")
print("=" * 60)


# ------------------------------------------------------
# Department Completion Rate
# ------------------------------------------------------

dept_completion = (

    training_dept

    .groupby("department")

    ["completion_status"]

    .apply(

        lambda x:
        (x == "Completed").mean() * 100

    )

)


# ------------------------------------------------------
# Department Performance Improvement
# ------------------------------------------------------

employee_perf = employees.merge(

    performance[
        [
            "employee_id",
            "performance_change"
        ]
    ],

    on="employee_id",

    how="left"

)


dept_performance = (

    employee_perf

    .groupby("department")

    ["performance_change"]

    .mean()

)


# ------------------------------------------------------
# Learning Effectiveness Score
# ------------------------------------------------------

benchmark = pd.concat(

    [dept_completion, dept_performance],

    axis=1

)

benchmark.columns = [

    "completion_rate",

    "avg_performance_gain"

]


benchmark["learning_score"] = (

    benchmark["completion_rate"]

    +

    benchmark["avg_performance_gain"] * 20

)


benchmark = benchmark.sort_values(

    by="learning_score"

)


print("\nDepartment Benchmarking:\n")

print(benchmark.round(2))


# ------------------------------------------------------
# CHART 6:
# DEPARTMENT BENCHMARK
# ------------------------------------------------------

plt.figure(figsize=(10, 6))

plt.barh(

    benchmark.index,

    benchmark["learning_score"]

)

plt.title(

    "Department Learning Effectiveness Ranking"

)

plt.xlabel(

    "Learning Effectiveness Score"

)

plt.ylabel(

    "Department"

)

plt.tight_layout()


plt.savefig(

    os.path.join(

        viz_path,

        "06_department_benchmark.png"

    )

)

plt.show()
