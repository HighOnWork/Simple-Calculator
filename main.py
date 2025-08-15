Reset = '\033[0m'
Red = '\033[31m'

Num1 = int(input("Please enter the first number: "))
Num2 = int(input("Please enter the second number: "))
Operator = input("Please enter your operator(+, -, /, *): ")

if Operator == '+':
    Final_Num = Num1 + Num2
    print(f"{Red}{Final_Num}{Reset}")    
elif Operator == '-':
    Final_Num = Num1 - Num2
    print(f"{Red}{Final_Num}{Reset}")
elif Operator == '/':
    Final_Num = Num1 / Num2
    print(f"{Red}{Final_Num}{Reset}")
elif Operator == '*':
    Final_Num = Num1 * Num2
    print(f"{Red}{Final_Num}{Reset}")    
else:
    print("Please choose an operator from the provided list.")