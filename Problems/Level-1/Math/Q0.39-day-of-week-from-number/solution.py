"""
Problem: Q0.39 - Day of Week from Number
Category: Math
Difficulty: Beginner
Level: Level 1
Track: CCD
Tags: .c, programming
Platform: SEED-IT Platform (https://seed-it.com)
Date Solved: 2026-12-31
Language: python3
Test Cases: 30 / 30 Passed (100%)
"""

n=int(input())
if n==0:
    print("Sunday")
elif n==1:
    print("Monday")
elif n==2:
    print("Tuesday")
elif n==3:
    print("Wednesday")
elif n==4:
    print("Thursday")
elif n==5:
    print("Friday")
elif n==6:
    print("Saturday")
else:
    print("Invalid")
