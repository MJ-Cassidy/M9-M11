# -*- coding: utf-8 -*-
"""
Created on Mon Mar 23 12:55:36 2026

@author: Micha
"""

t_msrp = 0
t_disc = 0

def disc_mrsp(msrp, mm, evc):
    if mm == 'Honda Accord':
        disc = msrp * .1
    elif mm == 'Toyota Rav4':
        disc = msrp * .15
    if evc == 'Y':
        disc = msrp * .3
    else: disc = msrp * .05
    n_msrp = msrp - disc
    return n_msrp
    
ans = input("Run program? ")

while ans == 'yes':
    mm = input("Enter vehicle make and model: ")
    msrp = float(input("Enter vehicle MSRP: $"))
    evc = input("Enter electric vehicle code (Y for yes, N for no): ")

    n_msrp = disc_mrsp(msrp, mm, evc)
    fmsrp = n_msrp + (n_msrp * .7)
    
    t_msrp += fmsrp
    disco = -(n_msrp - msrp)
    t_disc += disco
    
    print('\nMsrp of ', mm, ' after discount: $' + str(fmsrp))
    
    ans = input("\nRun program? ")
    
print('\nSum of all vehicles: $', t_msrp)
print('Sum of all discounts: $', t_disc)
    
    

    
    