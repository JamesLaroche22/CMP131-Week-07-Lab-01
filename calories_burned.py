#James Laroche
#CMP131 
#Week07 
#Lab01 
#calories_burned
#10/14/26 
print("=" * 36)
print("     Treadmill Calories Burned")
print("=" * 36)

calories_per_minute = 3.6
current_minutes = 0
calories_burned = 0.0

start_minutes = 5
end_minutes = 30
minute_increment = 5

# Final Output Header
print(f"{'Minutes':>10} | {'Calories Burned':>16}")
print("-" * 30)

for current_minutes in range(start_minutes, end_minutes + 1, minute_increment):
    calories_burned = current_minutes * calories_per_minute
    print(f"{current_minutes:>10} | {calories_burned:>16.1f}")