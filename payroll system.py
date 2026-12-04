full_name=input("What is your full name?  ")
department=input("What is your deparrment?  ")
monthly_salary=input("How much do you earn per month?  ")
performance_score=input("What is performance score?  ")

monthly_salary=int(monthly_salary)
performance_score=int(performance_score)

if performance_score >= 90:
    classification= "Excellent"
    bonus_percentage= 20
    
   
elif performance_score >= 80:
    classification= "Very Good"
    bonus_percentage= 15
    
    
elif performance_score >= 70:
    classification= "Good"
    bonus_percentage= 10
    
    
elif performance_score >= 60:
    classification= "Average"
    bonus_percentage= 5
    
    
else:
    classification= "poor"
    bonus_percentage= 0 
    monthly_bonus= 0
    
if monthly_salary >= 500000:
      tax_rate= 15
      tax=monthly_salary * 15 / 100
      
 
elif monthly_salary >= 300000:
     tax_rate= 10
     tax= monthly_salary * 10 / 100
     
else:
     tax_rate= 5
     tax= monthly_salary * 5 / 100
     
  
bonus_amount= monthly_salary * bonus_percentage / 100

final_amount= monthly_salary + bonus_amount - tax

annual_salary= monthly_salary * 12


print("**EMPLOYEE PAYROLL REPORT**")
print(f"Full Name : {full_name.upper()}")
print(f"Department: {department}")
print(f"Monthly salary: {monthly_salary}")
print(f"Performance Score: {performance_score}")
print(f"Classification: {classification}")
print(f"bonus_percentage: {bonus_percentage}%")
print(f"Bonus Amount: {bonus_amount}")
print(f"Tax Rate: {tax_rate}%")
print(f"Tax: {tax}")
print(f"Annual salary: {annual_salary}")
print(f"Total money paid: {final_amount}")