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
        current_savings=current_savings+current_savings*r/12
        current_savings=current_savings+annual_salary*(portion_saved/120000)
        months=months+1
        if(months/6-int(months/6)==0):
            if(months>1):
                annual_salary=annual_salary+annual_salary*0.07
    if(current_savings>250000):
        portion_saved1=portion_saved
        portion_saved=(portion_saved+portion_saved0)/2
    if(current_savings<250000):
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
