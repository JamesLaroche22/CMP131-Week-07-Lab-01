#James Laroche
#CMP131 
#Week07 
#Lab01 
#sum_of_numbers
#10/14/26 
print("=" * 36)
print("        Sum of Numbers Program")
print("=" * 36)


target_number = 0
total_sum = 0


while True:
    try:
        target_number = int(input("Enter a positive integer greater than 0: "))
        if target_number > 0:
            break
        else:
            print("Error: The number must be greater than zero. Please try again.")
    except ValueError:
        print("Error: Invalid input. Please enter a whole number greater than zero.")


for current_number in range(1, target_number + 1):
    total_sum += current_number

print("-" * 36)
print(f"Positive integer entered: {target_number}")
print(f"Sum of integers from 1 through {target_number}: {total_sum}")
print("-" * 36)
