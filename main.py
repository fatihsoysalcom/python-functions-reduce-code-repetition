# --- Calculating Averages WITHOUT Functions (Demonstrates Repetition) ---
print("--- Calculating Averages WITHOUT Functions ---")

# Scenario 1: Calculate average for a list of math grades
grades_math = [85, 90, 78, 92, 88]
total_math = 0
for grade in grades_math:
    total_math += grade
average_math = total_math / len(grades_math)
print(f"Math Grades: {grades_math}")
print(f"Average Math Grade: {average_math:.2f}")

print("-" * 30)

# Scenario 2: Calculate average for a list of science grades
# Notice the exact same logic is repeated here, which is inefficient.
grades_science = [75, 80, 85, 70, 95]
total_science = 0
for grade in grades_science:
    total_science += grade
average_science = total_science / len(grades_science)
print(f"Science Grades: {grades_science}")
print(f"Average Science Grade: {average_science:.2f}")

print("\n" + "=" * 40 + "\n")

# --- Calculating Averages WITH Functions (Demonstrates Reusability and DRY) ---
print("--- Calculating Averages WITH Functions (DRY Principle) ---")

# Define a function to calculate the average of a list of numbers.
# This encapsulates the logic, making it reusable and preventing repetition.
def calculate_average(numbers_list):
    """
    Calculates the average of a list of numbers.
    Handles empty lists by returning 0.0.
    """
    if not numbers_list:
        return 0.0 # Avoid ZeroDivisionError for empty lists
    total = sum(numbers_list) # Use built-in sum for simplicity
    return total / len(numbers_list)

# Scenario 3: Calculate average for history grades using the function
grades_history = [65, 70, 80, 75, 90]
# Call the function. The calculation logic is reused, not rewritten.
average_history = calculate_average(grades_history)
print(f"History Grades: {grades_history}")
print(f"Average History Grade: {average_history:.2f}")

print("-" * 30)

# Scenario 4: Calculate average for art grades using the same function
# Reusing the function for different data demonstrates the DRY (Don't Repeat Yourself) principle.
grades_art = [90, 92, 88, 95, 85]
average_art = calculate_average(grades_art)
print(f"Art Grades: {grades_art}")
print(f"Average Art Grade: {average_art:.2f}")

print("-" * 30)

# Scenario 5: Test with an empty list
grades_empty = []
average_empty = calculate_average(grades_empty)
print(f"Empty Grades List: {grades_empty}")
print(f"Average of Empty List: {average_empty:.2f}")

print("\nFunctions make code more organized, readable, and prevent repetition.")