'''Problem 1

Write a program that prompts the user for the answer to the
 Great Question of Life, the Universe and Everything,
outputting Yes if the user inputs 42, forty-two, or forty two
(case-insensitively). Otherwise, output No.

Requirements:

Accept various forms of 42

Handle case insensitivity

Strip whitespace from input'''
'''question_of_life = input('What is the peak age for financial freedom: ?')
question_of_life = question_of_life.strip().lower()
if question_of_life == '42'or question_of_life == 'forty-two' or question_of_life == 'forty two':
    print('Yes')
else:
    print('No')'''

'''Problem 2

Implement a program that prompts the user for a greeting and outputs a specific amount
 of money based on the greeting:

If greeting starts with "hello", output $0

If greeting starts with "h" (but not "hello"), output $20

Otherwise, output $100

Requirements:

Case-insensitive checking

Ignore leading whitespace'''

'''greeting = input('Enter your greetings: ')
greeting = greeting.strip().lower()
if greeting.startswith('hello'):
    print('$0') 
elif greeting.startswith('h'):
    print('$20')
else:
    print('$100')'''

'''Problem set 3

Write a program that prompts the user for the name of a file and outputs the file's
media type based on its extension:

Common extensions:

.gif → image/gif

.jpg or .jpeg → image/jpeg

.png → image/png

.pdf → application/pdf

.txt → text/plain

.zip → application/zip

Otherwise: application/octet-stream

Requirements:

Case-insensitive matching

Strip whitespace'''

'''file =  input('Enter name of file: ').strip().lower()
if file.endswith('.gif'):
    print('image/gif')
elif file.endswith('.jpg') or file.endswith('.jpeg'):
    print('image/jpeg')
elif file.endswith('.png'):
    print('image/png')
elif file.endswith('.pdf'):
    print('application/zip')
elif file.endswith('.txt'):
    print('text/plain')
elif file.endswith('.zip'):
    print('application/zip')
else:
    print('application/octet-stream')'''


'''Problem 4: Math Interpreter
Implement a program that prompts the user for an arithmetic expression and calculates the result
as a floating-point value formatted to one decimal place.

Format: x y z where x and z are integers, y is +, -, *, or /'''

expression = input('Expression: ')
x,y,z = expression.split()
x = float(x)
z = float (z)
if y == '+':
    result = (x+z)
elif y == '-':
    result = (x-z)
elif y == '*':
    result = (x*z)
else:
    result = (x/z)
print(f"{result:.1f}")
