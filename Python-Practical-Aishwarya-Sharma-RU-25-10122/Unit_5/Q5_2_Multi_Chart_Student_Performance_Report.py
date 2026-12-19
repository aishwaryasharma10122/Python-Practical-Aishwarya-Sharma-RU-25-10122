# Name: Aishwarya Sharma
# Roll Number: RU-25-10122
# Unit: 5
# Question Number: 5.2

import pandas as pd
import matplotlib.pyplot as plt


def grade(percentage):
    if percentage >= 90:
        return "A"
    elif percentage >= 80:
        return "B"
    elif percentage >= 70:
        return "C"
    elif percentage >= 60:
        return "D"
    return "F"


def main():
    # Twenty students and five subject scores (each score is out of 100).
    records = [
        ["S01", "Aarav", 88, 91, 84, 79, 90],
        ["S02", "Diya", 76, 82, 80, 85, 78],
        ["S03", "Ishaan", 95, 93, 97, 91, 96],
        ["S04", "Anaya", 68, 72, 70, 74, 69],
        ["S05", "Kabir", 81, 78, 83, 80, 82],
        ["S06", "Meera", 59, 64, 61, 66, 62],
        ["S07", "Arjun", 90, 88, 92, 94, 89],
        ["S08", "Sara", 73, 75, 77, 71, 74],
        ["S09", "Vivaan", 84, 86, 82, 88, 85],
        ["S10", "Aanya", 96, 98, 94, 97, 95],
        ["S11", "Reyansh", 62, 60, 65, 63, 61],
        ["S12", "Ira", 79, 81, 77, 83, 80],
        ["S13", "Advik", 87, 85, 89, 86, 88],
        ["S14", "Myra", 54, 58, 56, 60, 57],
        ["S15", "Krish", 92, 90, 91, 89, 93],
        ["S16", "Aditi", 70, 74, 72, 76, 73],
        ["S17", "Rohan", 83, 80, 85, 82, 84],
        ["S18", "Kiara", 98, 95, 96, 99, 97],
        ["S19", "Dev", 66, 68, 64, 69, 67],
        ["S20", "Tara", 77, 79, 75, 78, 81],
    ]
    columns = ["Student_ID", "Name", "Python", "Maths", "Statistics",
               "Computer", "English"]
    df = pd.DataFrame(records, columns=columns)
    subjects = columns[2:]

    df["Total"] = df[subjects].sum(axis=1)
    df["Percentage"] = df["Total"] / len(subjects)
    df["Grade"] = df["Percentage"].apply(grade)
    df.to_csv("student_performance.csv", index=False)

    print("--- STUDENT PERFORMANCE DATA ---")
    print(df.to_string(index=False))
    print("\nSubject averages:")
    averages = df[subjects].mean()
    print(averages)
    print("\nGrade distribution:")
    print(df["Grade"].value_counts().sort_index())

    # (a) Bar chart: average marks per subject with value labels.
    fig, ax = plt.subplots(figsize=(9, 5))
    bars = ax.bar(averages.index, averages.values, label="Average marks")
    ax.bar_label(bars, fmt="%.1f", padding=3)
    ax.set_title("Average Marks per Subject")
    ax.set_xlabel("Subjects")
    ax.set_ylabel("Average Marks")
    ax.set_ylim(0, 110)
    ax.grid(axis="y", linestyle="--", alpha=0.5)
    ax.legend()
    fig.tight_layout()
    fig.savefig("subject_average_bar.png", dpi=300)
    plt.close(fig)

    # (b) Pie chart: percentage grade distribution with the largest slice exploded.
    grade_counts = df["Grade"].value_counts().sort_index()
    explode = [0.1 if count == grade_counts.max() else 0
               for count in grade_counts.values]
    fig, ax = plt.subplots(figsize=(7, 7))
    ax.pie(grade_counts.values, labels=grade_counts.index, autopct="%1.1f%%",
           startangle=90, explode=explode)
    ax.set_title("Grade Distribution")
    ax.legend(grade_counts.index, title="Grades", loc="best")
    fig.tight_layout()
    fig.savefig("grade_distribution_pie.png", dpi=300)
    plt.close(fig)

    # (c) Histogram: distribution of overall percentages.
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.hist(df["Percentage"], bins=6, edgecolor="black", label="Students")
    ax.set_title("Distribution of Overall Percentages")
    ax.set_xlabel("Overall Percentage")
    ax.set_ylabel("Number of Students")
    ax.grid(axis="y", linestyle="--", alpha=0.5)
    ax.legend()
    fig.tight_layout()
    fig.savefig("percentage_histogram.png", dpi=300)
    plt.close(fig)

    print("\nSaved student_performance.csv and three 300-DPI chart images.")


if __name__ == "__main__":
    main()
