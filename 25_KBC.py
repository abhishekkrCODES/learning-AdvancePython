
# KBC Quiz Game

# List containing questions, options, correct answers and prize money
questions = [
    ["What is the capital of India?", ["A. Mumbai", "B. Delhi", "C. Kolkata", "D. Chennai"], "B", 1000],

    ["Who is known as the Father of the Nation?", ["A. Nehru", "B. Bhagat Singh", "C. Mahatma Gandhi", "D. Subhash Chandra Bose"], "C", 2000],

    ["Which language is used for AI and ML?", ["A. HTML", "B. Python", "C. CSS", "D. SQL"], "B", 5000],

    ["Which planet is known as the Red Planet?", ["A. Earth", "B. Jupiter", "C. Mars", "D. Venus"], "C", 10000],

    ["Who developed Python?", ["A. Dennis Ritchie", "B. James Gosling", "C. Guido van Rossum", "D. Elon Musk"], "C", 20000]
]


# Variable to store winning amount
total_amount = 0

print("=" * 45)
print("       WELCOME TO KAUN BANEGA CROREPATI")
print("=" * 45)

# Display questions one by one
for i in range(len(questions)):

    print(f"\nQuestion {i + 1}: {questions[i][0]}")

    # Display all four options
    for option in questions[i][1]:
        print(option)

    # Take answer from user
    answer = input("Enter your answer (A/B/C/D): ").upper()

    # Check the answer
    if answer == questions[i][2]:

        total_amount = questions[i][3]

        print("Correct Answer!")
        print("You won Rs.", total_amount)

    else:
        print("Wrong Answer!")
        print("Correct Answer:", questions[i][2])
        break

# Display final winning amount
print("\n" + "=" * 45)
print("           GAME OVER!")
print("Your final winning amount is Rs.", total_amount)
print("=" * 45)
