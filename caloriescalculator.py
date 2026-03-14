def calculate_bmr(weight_kg, height_cm, age, gender):
    if gender.lower() == 'male':
        return(10 * weight_kg) + (6.25 * height_cm) - (5*age) +5
    else:
        return (10 * weight_kg) + (6.25 * height_cm) - (5*age) -161

def calculate_tdee(bmr, activity_level):
    multipliers = {
        'none': 1.2,
        'light': 1.375,
        'moderate': 1.55,
        'active':1.725
    }
    return bmr * multipliers.get(activity_level, 1.2)
def adjust_for_goal(tdee, goal):
    if goal == 'lose':
        return tdee - 500
    if goal == 'gain':
        return tdee + 500
    if goal == 'maintain':
        return tdee

#Ask the user for their data
weight = float(input("Enter weight (kg): "))
height = float(input("Enter height (cm): "))
age = int(input("Enter age: "))
gender = input("Enter gender (male/female): ")

#Call the first function and SAVE the return value in a variable
my_bmr = calculate_bmr(weight, height, age, gender)

#. Ask for activity and calculate the final TDEE
activity = input("Enter activity level (none, light, moderate, active): ")
my_tdee = calculate_tdee(my_bmr, activity)

#user goal
user_goal = input("enter goal(maintain, lose, gain): ").lower()
final_calories = adjust_for_goal(my_tdee, user_goal)

# Show the result
print(f"To {user_goal} weight, you should eat {round(final_calories)} calories a day.")
