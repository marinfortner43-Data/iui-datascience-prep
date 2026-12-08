total_credits = 120 
transfer_credits = 27 
semesters = 6 

remaining_credits = total_credits - transfer_credits
average_credits = remaining_credits / semesters

if average_credits <= 15:
    print(f"Average per semester: {average_credits:.1f}")
    print("Comfortable pace!")
elif average_credits <= 16.5:
    print(f"Average per semester: {average_credits:.1f}")
    print("Watch workload")
else:
    print(f"Average per semester: {average_credits:.1f}")
    print("Consider summer credits")
