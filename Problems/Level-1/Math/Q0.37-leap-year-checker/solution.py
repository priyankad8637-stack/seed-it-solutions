"""
Problem: Q0.37 - Leap Year Checker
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

year=int(input())
if(year%400==0 or year%100!=0 and year%4==0):
    print("Leap Year")
else:
    print("Not a Leap Year")
