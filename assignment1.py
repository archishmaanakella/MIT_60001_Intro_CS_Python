# Assignment 1: calculate how many months it takes to save for a home
# using monthly savings, investment returns, and semiannual salary raises.

annual_salary=float(input("Enter your annual salary:" ) )
portion_saved=float(input("Enter the percent of your salary to save, as a decimal:" ) )
total_cost=float(input("Enter the cost of your dream home: " ))
semi_annual_raise=float(input("Enter the semiannual raise, as a decimal:" ))
portion_down_payment=total_cost*0.25
r=0.04
current_savings=0
months=0
while(current_savings<portion_down_payment):
    current_savings=current_savings+current_savings*r/12
    current_savings=current_savings+annual_salary*portion_saved/12
    months=months+1
    if(months/6-int(months/6)==0):
       if(months>1):
           annual_salary=annual_salary+annual_salary*semi_annual_raise
print("Number of months:"+str(months))
