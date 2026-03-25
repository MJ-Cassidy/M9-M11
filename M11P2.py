# -*- coding: utf-8 -*-
"""
Created on Wed Mar 25 12:37:39 2026

@author: Micha
"""

def compute_avg(ex1, ex2, ex3):
    total = ex1 + ex2 + ex3
    avg = total / 3
    return total, avg

name = input("Enter student last name: ")
ex1 = float(input("\nEnter exam 1 score: "))
ex2 = float(input("Enter exam 2 score: "))
ex3 = float(input("Enter exam 3 score: "))

total, avg = compute_avg(ex1, ex2, ex3)

print('\n', name)
print('Total points on exams: ', total)
print(f'Average test score: {avg: .3f}')
