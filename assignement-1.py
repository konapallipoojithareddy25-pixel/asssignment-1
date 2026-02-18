#!/usr/bin/env python
# coding: utf-8

# In[1]:


annual_salary = float(input("Enter your annual salary: "))
portion_saved = float(input("Enter the percent of your salary to save, as a decimal: "))
total_cost = float(input("Enter the cost of your dream home: "))

down_payment = 0.25 * total_cost
current_savings = 0
monthly_salary = annual_salary / 12
months = 0

while current_savings < down_payment:
    current_savings += current_savings * 0.04 / 12 + monthly_salary * portion_saved
    months += 1

print(f"Number of months: {months}")

Enter your annual salary: 120000
Enter the percent of your salary to save, as a decimal: .10
Enter the cost of your dream home: 1000000
Number of months: 183

# In[2]:


annual_salary = float(input("Enter your starting annual salary: "))
portion_saved = float(input("Enter the percent of your salary to save, as a decimal: "))
total_cost = float(input("Enter the cost of your dream home: "))
semi_annual_raise = float(input("Enter the semi-annual raise, as a decimal: "))

down_payment = 0.25 * total_cost
current_savings = 0
months = 0

while current_savings < down_payment:
    monthly_salary = annual_salary / 12
    current_savings += current_savings * 0.04 / 12 + monthly_salary * portion_saved
    months += 1
    if months % 6 == 0:
        annual_salary *= (1 + semi_annual_raise)

print(f"Number of months: {months}")

Enter your starting annual salary: 120000
Enter the percent of your salary to save, as a decimal: .05
Enter the cost of your dream home: 500000
Enter the semi-annual raise, as a decimal: .03
Number of months: 142

# In[3]:


def savings(salary, rate):
    monthly = salary / 12.0
    current = 0.0
    for month in range(36):
        current += current * (0.04/12) + monthly * rate
        if month % 6 == 5:
            monthly *= 1.07
    return current

def find_rate(salary):
    target = 250000
    if savings(salary, 1.0) < target:
        return None, 0
    
    low, high, steps = 0, 10000, 0
    while low <= high:
        steps += 1
        mid = (low + high) // 2
        rate = mid / 10000.0
        saved = savings(salary, rate)
        
        if abs(saved - target) <= 100:
            return rate, steps
        elif saved < target:
            low = mid + 1
        else:
            high = mid - 1
    return high/10000.0, steps

# Main
salary = float(input("Enter the starting salary: "))
result = find_rate(salary)
if result[0] is None:
    print("It is not possible to pay the down payment in three years.")
else:
    print(f"Best savings rate: {result[0]:.4f}")
    print(f"Steps in bisection search: {result[1]}")

Enter the starting salary: 150000
Best savings rate: 0.4410
Steps in bisection search: 12