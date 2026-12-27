"""Python Quiz Application (command line).  Run:  python quiz_app.py"""

import random

# (question, [options; the FIRST one is correct], explanation)
QUESTIONS = [
    ("Which keyword defines a function?", ["def", "func", "function", "lambda def"],
     "Functions start with 'def'."),
    ("Which of these is immutable?", ["tuple", "list", "dict", "set"],
     "A tuple cannot be changed after it is created."),
    ("What does len([1, 2, 3]) return?", ["3", "2", "6", "1"],
     "len() counts the items."),
    ("What is the output of 7 // 2?", ["3", "3.5", "4", "1"],
     "// is floor division."),
    ("What type does input() return?", ["str", "int", "float", "Depends on the input"],
     "input() always returns a string."),
    ("Which symbol starts a comment?", ["#", "//", "/*", "--"],
     "Python comments start with #."),
    ("What is 'abc'[::-1]?", ["cba", "abc", "c", "An error"],
     "A step of -1 reverses the string."),
    ("Which block handles exceptions?", ["except", "catch", "handle", "error"],
     "Python uses try and except."),
    ("What does range(3) produce?", ["0, 1, 2", "1, 2, 3", "0, 1, 2, 3", "3"],
     "range() starts at 0 and stops before the end."),
    ("Which creates an empty set?", ["set()", "{}", "[]", "()"],
     "{} creates an empty dictionary."),
]

LETTERS = "ABCD"


def get_answer():
    while True:
        answer = input("Your answer (A-D): ").strip().upper()
        if len(answer) == 1 and answer in LETTERS:
            return LETTERS.index(answer)
        print("Please type A, B, C or D.")


def run_quiz(count=5):
    score = 0
    for number, (question, options, why) in enumerate(random.sample(QUESTIONS, count), 1):
        shuffled = random.sample(options, len(options))
        print(f"\nQ{number}. {question}")
        for letter, option in zip(LETTERS, shuffled):
            print(f"  {letter}) {option}")

        if shuffled[get_answer()] == options[0]:
            score += 1
            print("Correct!", why)
        else:
            print(f"Wrong. Answer: {options[0]}. {why}")

    print(f"\nScore: {score}/{count} ({score * 100 // count}%)")


def main():
    print("=== Python Quiz ===")
    while True:
        run_quiz()
        if input("\nPlay again? (y/N): ").strip().lower() != "y":
            break
    print("Thanks for playing!")


if __name__ == "__main__":
    main()
