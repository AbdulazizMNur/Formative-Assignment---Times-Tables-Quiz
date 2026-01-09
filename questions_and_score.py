import time
import random


def run_quiz(num_questions):
    correct = 0
    total = num_questions

    start_time = time.time()

    for i in range(1, num_questions + 1):
        a = random.randint(2, 12)
        b = random.randint(2, 12)
        answer = a * b

        user_answer = input("Q" + str(i) + ": What is " + str(a) + " x " + str(b) + "? ")

        while user_answer.isdigit() == False:
            print("Invalid Entry - Please enter a valid number")
            user_answer = input("Q" + str(i) + ": What is " + str(a) + " x " + str(b) + "? ")

        user_answer = int(user_answer)

        if user_answer == answer:
            print("Correct!")
            correct = correct + 1

        elif user_answer < answer:
            print("Too low! Correct answer is", answer)

        else:
            print("Too high! Correct answer is", answer)

    end_time = time.time()
    duration = end_time - start_time

    return correct, total, duration


def calculate_percentage(correct, total):
    percentage = (correct / (total)) * 100
    return percentage
