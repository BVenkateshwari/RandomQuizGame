import random

# Quiz questions stored as a list of dictionaries
questions = [
    {
        "question": "What is the capital of France?",
        "options": ["A. London", "B. Paris", "C. Rome", "D. Berlin"],
        "answer": "B"
    },
    {
        "question": "Which language is used to create web pages?",
        "options": ["A. HTML", "B. Python", "C. C++", "D. Java"],
        "answer": "A"
    },
    {
        "question": "What is 10 + 5?",
        "options": ["A. 12", "B. 15", "C. 20", "D. 25"],
        "answer": "B"
    },
    {
        "question": "Which planet is known as the Red Planet?",
        "options": ["A. Earth", "B. Jupiter", "C. Mars", "D. Venus"],
        "answer": "C"
    },
    {
        "question": "Which keyword is used to define a function in Python?",
        "options": ["A. function", "B. define", "C. def", "D. fun"],
        "answer": "C"
    },
    {
        "question": "Which data type stores multiple items in an ordered collection?",
        "options": ["A. List", "B. Integer", "C. Boolean", "D. Float"],
        "answer": "A"
    },
    {
        "question": "Which symbol is used for comments in Python?",
        "options": ["A. //", "B. #", "C. <!--", "D. **"],
        "answer": "B"
    },
    {
        "question": "What does CPU stand for?",
        "options": [
            "A. Central Processing Unit",
            "B. Computer Personal Unit",
            "C. Central Program Utility",
            "D. Computer Processing User"
        ],
        "answer": "A"
    },
    {
        "question": "Which module is used to generate random numbers in Python?",
        "options": ["A. math", "B. random", "C. numbers", "D. generate"],
        "answer": "B"
    },
    {
        "question": "Which loop is commonly used to iterate through a list?",
        "options": ["A. if", "B. for", "C. def", "D. import"],
        "answer": "B"
    }
]


# Function to display a question
def display_question(question_data, number):
    print(f"\nQuestion {number}: {question_data['question']}")

    for option in question_data["options"]:
        print(option)


# Function to get and validate user input
def get_answer():
    while True:
        answer = input("Enter your answer (A, B, C, or D): ").upper()

        if answer in ["A", "B", "C", "D"]:
            return answer
        else:
            print("Invalid input. Please enter A, B, C, or D.")


# Function to calculate and display the final score
def show_result(score, total):
    percentage = (score / total) * 100

    print("\n" + "=" * 40)
    print("QUIZ COMPLETE!")
    print("=" * 40)

    print(f"Correct answers: {score}")
    print(f"Total questions: {total}")
    print(f"Score: {percentage:.1f}%")

    if percentage >= 80:
        print("Excellent work!")
    elif percentage >= 60:
        print("Good job!")
    elif percentage >= 40:
        print("Not bad. Keep practicing!")
    else:
        print("Keep studying and try again!")


# Main quiz function
def play_quiz():
    score = 0

    # Create a copy so the original list is not changed
    quiz_questions = questions.copy()

    # Randomly shuffle the questions
    random.shuffle(quiz_questions)

    print("=" * 40)
    print("      WELCOME TO THE QUIZ GAME")
    print("=" * 40)

    name = input("Enter your name: ")

    print(f"\nHello, {name}! Let's start the quiz.")
    print("There are 10 questions.")
    print("Each correct answer gives you 1 point.")

    # Loop through all questions
    for number, question_data in enumerate(quiz_questions, start=1):
        display_question(question_data, number)

        user_answer = get_answer()

        # Conditional statement to check answer
        if user_answer == question_data["answer"]:
            print("Correct!")
            score += 1
        else:
            print(f"Wrong! The correct answer was {question_data['answer']}.")

    # Display final score
    show_result(score, len(quiz_questions))


# Start the game
play_quiz()