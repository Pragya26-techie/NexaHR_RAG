"""Command-line demo of the HR Policy Assistant.
Run with: python main.py
"""
from hr_assistant.pipeline import ask,build_hr_assistant

def main():
    print("Buildint the HR policy assistant..")
    agent = build_hr_assistant()
    print("Assitant ready \n")

    demo_questions = [
        "How many paid annual leave days do i get?",
        "What is the notice period during probation?",
        "Can i work from home evry day?",
    ]

    for question in demo_questions:
        print("=" * 60)
        print("QUESTION:",question)
        print("-" * 60)
        answer = ask(agent,question)
        print("Answer:",answer)
        print("=" * 60)
        print()

if __name__ == "__main__":
    main()
