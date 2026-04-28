habit = input("Enter the habit you want to track: ").title()
days_done = 0

# Loop for 7 days
for day in range(1, 8):
 done = input(f"Day {day}: Did you do '{habit}' today? (y/n): ").lower()
 if done == 'y':
 days_done += 1
print(f"\nYou completed '{habit}' {days_done}/7 days this week!")
