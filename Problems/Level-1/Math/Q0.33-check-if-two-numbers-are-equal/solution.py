"""
Problem: Q0.33 - Check if Two Numbers are Equal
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

a,b = map(int,input().split())
if a==b and b==a:
    print("Equal")
else:
    print("Not Equal")
