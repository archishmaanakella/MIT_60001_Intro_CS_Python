# Assignment 2: use bisection search to find the savings rate needed
# to save $250,000 for a down payment within 36 months, including
# investment returns and semiannual salary raises.

import math

annual_salary=float(input("Enter your annual salary:" ) )
r=0.04
a=annual_salary
current_savings=0
months=0
bs=0
q=0
portion_saved0=0
portion_saved1=10000
portion_saved=5000
while(math.fabs(current_savings-250000)>100):
    current_savings=0
    while(months<36):
        # Add monthly investment returns and savings from the salary.
        current_savings=current_savings+current_savings*r/12
        current_savings=current_savings+annual_salary*(portion_saved/120000)
        months=months+1
        if(months/6-int(months/6)==0):
            if(months>1):
                # Apply the seven percent raise every six months.
                annual_salary=annual_salary+annual_salary*0.07
    if(current_savings>250000):
        # The rate is too high, so reduce the upper search bound.
        portion_saved1=portion_saved
        portion_saved=(portion_saved+portion_saved0)/2
    if(current_savings<250000):
        # The rate is too low, so increase the lower search bound.
        portion_saved0=portion_saved
        portion_saved=(portion_saved1+portion_saved)/2
    bs=bs+1
    annual_salary=a
    months=0
    print(portion_saved)
    if(10000-portion_saved<0.01):
        current_savings=250000
        q=1
if(q==0):
    print("Best savings rate:" +str(int(portion_saved)/10000))
    print("Steps in bisection search:" +str(bs))
if(q==1):
    print("It is not possible to pay the down payment in three years")
