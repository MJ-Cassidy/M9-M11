# -*- coding: utf-8 -*-
"""
Created on Thu Mar 19 17:46:59 2026

@author: Micha
"""

name = input("enter player name (enter 'no' to stop): ")
count = 0

def bat_avg(hits, bats):
    avg = hits / bats
    if bats < hits:
        print("error: number of hits is greater than number of bats")
        name = 'no'
    else: return avg

while name != 'no':
    hits = float(input("enter number of hits: "))
    bats = float(input("enter number of times player was at bat: "))
    avg = bat_avg(hits, bats)
        
    count += 1
    print("Batting average: ", avg)
    
    name = input("\nenter player name (enter 'no' to stop): ")
    
print(count, " Player(s)")