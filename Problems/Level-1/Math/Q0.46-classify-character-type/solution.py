"""
Problem: Q0.46 - Classify Character Type
Category: Math
Difficulty: Beginner
Level: Level 1
Track: CCD
Tags: .c, programming
Platform: SEED-IT Platform (https://seed-it.com)
Date Solved: 2026-12-29
Language: python3
Test Cases: 30 / 30 Passed (100%)
"""

a=input()
if a.isdigit():
    print("NUMBER")
elif a.isalpha():
    print("ALPHABET")
else:
    print("SPECIAL CHARACTER")
