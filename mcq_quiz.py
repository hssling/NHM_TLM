#!/usr/bin/env python3
"""
MCQ Quiz for National Health Mission (NHM)
"""

questions = [
    {
        "question": "When was the National Health Mission launched?",
        "options": ["A) 2005", "B) 2013", "C) 2018", "D) 2020"],
        "answer": "B"
    },
    {
        "question": "What is the primary objective of NHM?",
        "options": ["A) Medical education", "B) Universal health coverage", "C) Drug manufacturing", "D) Health insurance only"],
        "answer": "B"
    },
    {
        "question": "Which program provides cash incentives for institutional deliveries?",
        "options": ["A) Ayushman Bharat", "B) Janani Suraksha Yojana", "C) Rashtriya Swasthya Bima Yojana", "D) National Mental Health Programme"],
        "answer": "B"
    },
    {
        "question": "What is the role of ASHA workers in NHM?",
        "options": ["A) Only vaccination", "B) Health promotion and service delivery", "C) Only data collection", "D) Medical treatment only"],
        "answer": "B"
    },
    {
        "question": "Which health indicator has shown the most improvement under NHM?",
        "options": ["A) Cancer incidence", "B) Institutional deliveries", "C) Malaria cases", "D) Road accidents"],
        "answer": "B"
    }
]

def run_quiz():
    score = 0
    total = len(questions)

    print("NHM MCQ Quiz")
    print("=" * 30)

    for i, q in enumerate(questions, 1):
        print(f"\nQuestion {i}: {q['question']}")
        for option in q['options']:
            print(option)

        answer = input("Your answer (A/B/C/D): ").strip().upper()
        if answer == q['answer']:
            print("Correct!")
            score += 1
        else:
            print(f"Wrong! Correct answer is {q['answer']}")

    print(f"\nQuiz Complete! Your score: {score}/{total}")
    percentage = (score / total) * 100
    print(f"Percentage: {percentage:.1f}%")

    if percentage >= 80:
        print("Excellent! You have a strong understanding of NHM.")
    elif percentage >= 60:
        print("Good job! Review the material for better understanding.")
    else:
        print("You may need to study more. Refer to the chapters.")

if __name__ == "__main__":
    run_quiz()