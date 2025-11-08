# src/puzzle_generator.py
import random

def generate_problem(difficulty):
    """
    Generate a math problem based on difficulty level.
    Returns problem string and correct answer.
    """
    if difficulty == "Easy":
        a, b = random.randint(1, 10), random.randint(1, 10)
        op = random.choice(["+", "-"])
    elif difficulty == "Medium":
        a, b = random.randint(1, 50), random.randint(1, 50)
        op = random.choice(["+", "-", "*"])
    else:  # Hard
        a, b = random.randint(1, 100), random.randint(1, 100)
        op = random.choice(["+", "-", "*", "/"])
        if op == "/":
            b = random.randint(1, 10)
            a = b * random.randint(1, 10)

    problem = f"{a} {op} {b}"
    answer = round(eval(problem), 2)
    return problem, answer
