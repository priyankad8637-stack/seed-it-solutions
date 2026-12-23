"""
Problem: Q0.145 - Print Array in Reverse Order
Category: Arrays
Difficulty: Beginner
Level: Level 1
Track: CCD
Tags: .c, programming
Platform: SEED-IT Platform (https://seed-it.com)
Date Solved: 2026-12-23
Language: python3
Test Cases: 30 / 30 Passed (100%)
"""

n = int(input())
arr = list(map(int,input().split()))
for i in range(n-1,-1,-1):
    print(arr[i],end=" ")
