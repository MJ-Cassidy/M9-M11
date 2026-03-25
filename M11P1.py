# -*- coding: utf-8 -*-
"""
Created on Tue Mar 24 02:05:57 2026

@author: Micha
"""

def compute_disc(quantity, price, disc):
    ext = quantity * price
    disc_p = ext - (ext * disc)
    disc_am = ext - disc_p
    return disc_p, disc_am


quantity = float(input("Enter quantity to purchase: "))
price = float(input("Enter unit price: $"))
disc = float(input("Enter discount amount as a decimal: "))

disc_p, disc_am = compute_disc(quantity, price, disc)

print(f'\nDiscounted price: ${disc_p: .2f}')
print(f'Discounted amount: ${disc_am: .2f}')