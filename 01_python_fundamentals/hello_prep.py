# Lesson 1: Variables, Data Types, Conditionals, and f-strings (DSCI-D 210 Prep)

school = "IU Indianapolis"
major = "Data Science (B.S.)"
transfer_credits = 27
total_credits = 120

remaining_credits = total_credits - transfer_credits
avg_per_semester = remaining_credits / 6

print(f"Target program: {major} at {school}")
print(f"Transfer credits: {transfer_credits} | Remaining: {remaining_credits}")
print(f"Average across 6 semesters: {avg_per_semester:.1f} credits/semester")

if avg_per_semester <= 15.5:
    print("Status: Manageable 3-year pace.")
else:
    print("Status: Consider light summer coursework to balance load.")
