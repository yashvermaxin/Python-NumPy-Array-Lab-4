import sys
import pandas as pd


def main():
    lines = [line.strip() for line in sys.stdin if line.strip()]
    if not lines:
        print("No Eligible Students")
        return

    n = int(lines[0])
    records = []

    for line in lines[1 : 1 + n]:
        parts = line.split()
        name = parts[0]
        marks = float(parts[1])
        attendance = float(parts[2])
        records.append({
            "name": name,
            "marks": marks,
            "attendance": attendance,
        })

    if not records:
        print("No Eligible Students")
        return

    df = pd.DataFrame(records)
    eligible = df[(df["marks"] >= 60) & (df["attendance"] >= 75)].copy()

    if eligible.empty:
        print("No Eligible Students")
        return

    eligible = eligible.sort_values(
        by=["marks", "name"], ascending=[False, True]
    ).reset_index(drop=True)

    for _, row in eligible.iterrows():
        marks_str = int(row["marks"]) if row["marks"].is_integer() else row["marks"]
        att_str = (
            int(row["attendance"])
            if row["attendance"].is_integer()
            else row["attendance"]
        )
        print(f"{row['name']} {marks_str} {att_str}")

    print(f"Total Eligible: {len(eligible)}")


if __name__ == "__main__":
    main()
