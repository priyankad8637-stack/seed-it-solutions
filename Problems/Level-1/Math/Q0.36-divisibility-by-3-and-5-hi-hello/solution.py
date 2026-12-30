"""
Problem: Q0.36 - Divisibility by 3 and 5 (Hi-Hello)
Category: Math
Difficulty: Beginner
Level: Level 1
Track: CCD
Tags: .c, programming
Platform: SEED-IT Platform (https://seed-it.com)
Date Solved: 2026-12-30
Language: python3
Test Cases: 30 / 30 Passed (100%)
"""

n=int(input())
if n%3==0 and n%5==0:
    print("HiHello")
elif n%3==0:
    print("Hi")
elif n%5==0:
    print("Hello")
else:
    print("")
