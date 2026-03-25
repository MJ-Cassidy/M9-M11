# -*- coding: utf-8 -*-
"""
Created on Wed Mar 18 20:20:37 2026

@author: Micha
"""

def compute_ext(p, q):
    ext = p * q
    if ext >= 10000:
        ext = ext * .9
    return ext 

count = 0
total_ext = 0

score = ''
total_score = ''

ans = input("run program? \n")

while ans == 'yes':
    
    q = float(input("enter quantity to purchase: "))
    p = float(input("enter price per unit: $"))
    
    ext = compute_ext(p, q)
    
    total_ext += ext
    count += 1
    
    
    
    score = '\n order ' + str(count) + '\nquantity of order: ' + str(q) + '\n' + 'price per unit: $' + str(p) + '\n' + 'extended price: $' + str(ext) + '\n \n'
    print(score)
    total_score += score 
    
    
    ans = input("run program again? \n")
print(total_score + 'total extended price: $' + str(total_ext) + '\n')