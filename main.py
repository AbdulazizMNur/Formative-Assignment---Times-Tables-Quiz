# starts the program and prints the results

from int_validation import ask_int
from questions_and_score import run_quiz, calculate_percentage

print("Times Tables Quiz")

num_questions = ask_int("How many questions? ")

correct, total, duration = run_quiz(num_questions)
percentage = calculate_percentage(correct, total)

print("Finished!")
print("Score:", correct, "/", total)
print("Percentage:", round(percentage, 1), "%")
print("Time:", round(duration, 1), "seconds")
