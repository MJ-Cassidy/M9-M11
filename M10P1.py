# -*- coding: utf-8 -*-
"""
Created on Fri Mar 20 16:09:42 2026

@author: Micha
"""

ans = input("Run program? ")

score = ''

def sales_forecast(month, sales):
    if month in ["Dec", "Jan", "Feb"]:
        fc_percent = .1
    elif month in ["Mar", "Apr", "May"]:
        fc_percent = .15
    elif month in ["Jun", "Jul", "Aug"]:
        fc_percent = .2
    elif month in ["Sep", "Oct", "Nov"]:
        fc_percent = .25
    forecast = sales + (sales * fc_percent)
    return forecast
    


while ans == "yes":
    name = input("Enter last name: ")
    month = input("Enter current month: ")
    sales = float(input("Enter # of sales this month: "))
    forecast = sales_forecast(month, sales)
    
    score = '\n' + name + '\n' + month + ' Number of sales:' + str(sales) + "\nnext month's sales forecast: " + str(forecast) + '\n'
    print(score)
    
    ans = input("Run program? ")