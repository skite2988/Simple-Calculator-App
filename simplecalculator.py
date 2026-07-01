class Calculator:
    def add(self, num1, num2):
        return num1 + num2

    def subtract(self, num1, num2):
        return num1 -num2

    def multiply(self, num1, num2):
        return num1 * num2

    def divide(self, num1, num2):
        if num2 == 0:
            return "You cannot divide by zero."
        return num1 / num2

calc = Calculator()
while True:

    print('Simple Calculator')
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print('5. Goodbye')


    choice = input('Choose an option 1-5: ')

    if choice == '5':
        print('Goodbye!')
        break

    num1 = float(input('Enter the first number: '))
    num2 = float(input('Enter the second number: '))

    if choice == '1':
        print('Answer: ', calc.add(num1, num2))

    elif choice == '2':
        print('Answer: ', calc.subtract(num1, num2))

    elif choice == '3':
        print('Answer: ', calc.multiply(num1, num2))

    elif choice == '4':
        print('Answer: ', calc.divide(num1, num2))

    else:
        print('Invalid choice.')
