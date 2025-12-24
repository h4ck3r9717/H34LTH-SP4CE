## calculator function
def calcuulator(numb1,numb2,operator):
    if operator == '+':
        return numb1 + numb2
    elif operator == '-':
        return numb1 - numb2
    elif operator == '*':
        return numb1 * numb2
    elif operator == '/':
        if numb2 == 0:
            return 'INVALID OPERATOR$'
        return numb1 / numb2
    else:
        return 'INVALID OUTPUT NIGGER'
    
##Message function
def message():
    print('Welcome to wubba lubba calculator')
    #Users entry and login function
    first_name = str(input('Enter first name:'))
    second_name = str(input('Enter second name:'))
    initials = first_name[0].upper() + second_name[0].upper()
    return f'Welcome operotor,Your logins are : {initials}'

    
print (message())

try:
    numb1 = float(input('Enter number'))
    numb2 = float(input('Enter number:'))
    operator = input('Choose operator:(+,-,*,/)')
    
    result = calcuulator(numb1,numb2,operator)
    print(f'Your result are: {result}')

except ValueError:
    print("Error: Please enter valid numbers only")
    