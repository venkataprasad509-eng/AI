
number = 10

if number > 0:
    print("The number is positive")
else:
    print("The number is not positive")





### fitness

# Program: Simple Menu for a Fitness App
# It suggests activities based on user's age, fitness level, and goal

print("Welcome to the Fitness Activity Suggester!")

# Get user input
age = int(input("Enter your age: "))
fitness_level = input("Enter your fitness level (beginner/intermediate/advanced): ").lower()
goal = input("Enter your goal (weight loss/muscle gain/flexibility): ").lower()

# Check age
if age < 10:
    print("You're too young for intense exercises. Try fun outdoor games!")
elif age <= 18:
    # Teenager
    if fitness_level == "beginner":
        print("Try light cardio and bodyweight exercises.")
    elif fitness_level == "intermediate":
        print("Include cardio, strength training, and flexibility exercises.")
    else:
        print("You can handle advanced workouts, but don't overdo it.")
elif age <= 50:
    # Adult
    if goal == "weight loss":
        if fitness_level == "beginner":
            print("Start with walking, light jogging, and simple home workouts.")
        elif fitness_level == "intermediate":
            print("Add strength training, HIIT, and moderate cardio sessions.")
        else:
            print("High-intensity interval training (HIIT) with advanced strength workouts is ideal.")
    elif goal == "muscle gain":
        if fitness_level == "beginner":
            print("Focus on basic strength training and protein-rich diet.")
        elif fitness_level == "intermediate":
            print("Include compound lifts and moderate weights.")
        else:
            print("Heavy lifting with progressive overload is recommended.")
    elif goal == "flexibility":
        print("Yoga, Pilates, and stretching routines are perfect.")
    else:
        print("Goal not recognized. Try weight loss, muscle gain, or flexibility.")
else:
    # Senior
    print("Low-impact exercises like walking, swimming, and stretching are ideal for you.")

print("Stay consistent and have fun while exercising!")
