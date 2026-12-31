"""
Problem: Q0.49 - Find Cartesian Quadrant of Point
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

x,y=map(int,input().split())
if x==0 and y==0:
    print("Point lies at the origin")
elif x>0 and y>0:
    print("Point lies in the First quandrant")
elif x<0 and y>0:
    print("Point lies in the Second quandrant")
elif x<0 and y<0:
    print("Point lies in the Third quandrant")
elif x>0 and y<0:
    print("Point lies in the Fourth quandrant")
