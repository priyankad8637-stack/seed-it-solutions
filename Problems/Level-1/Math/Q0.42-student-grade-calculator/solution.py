"""
Problem: Q0.42 - Student Grade Calculator
Category: Math
Difficulty: Beginner
Level: Level 1
Track: CCD
Tags: .c, programming
Platform: SEED-IT Platform (https://seed-it.com)
Date Solved: 2026-12-21
Language: python3
Test Cases: 30 / 30 Passed (100%)
"""

n = int(input())
if (n>=91):
    print("Grade A")
elif(76<=n<=90):
    print("Grade B")
elif(61<=n<=75):
    print("Grade C")
else:
    print("Grade D")
