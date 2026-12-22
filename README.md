**Calculator**

The calculator gets a math expression from the user as a string and solves it according to the order of operations and parentheses


**How the calculator works**

First we get an expression from the user and remove all spaces and tabs  
We go through the string and convert it into a list  
Each part of the expression is converted to its matching type

Numbers are converted to int or float depending on their value  
Parentheses are kept as strings  
Each operator is converted to its matching object using a dictionary that stores all the operators

After creating the list we check if the expression is valid  
We check if the list is empty and if the first and last elements are valid  
We also check if the parentheses are balanced and if the order of the elements in the list follows the calculator rules

If something is wrong we raise an error

After that we send the list to the ExpressionSolver class


**The algorithm**

We go through the list from left to right and use a stack to save the indexes of the opening parentheses

Every time we reach an opening parenthesis we add its index to the stack  
When we reach a closing parenthesis we know that the last index we saved is the index of its matching opening parenthesis  
This way we always solve the inner parentheses first

We send the expression inside the parentheses to a method that solves expressions without parentheses

After getting the result we replace the whole expression including the parentheses with its result  
We remove the last index from the stack and go back to that index to continue going through the list

We repeat this process until there are no parentheses left  
Then we use the same method to solve the rest of the expression

For example

2*(3+(5-2)^2)  
2*(3+3^2)  
2*(3+9)  
2*12  
24


**Solving an expression without parentheses**

We go through the list and look for the operator with the highest priority that has all the numbers it needs to perform the calculation

If two operators have the same priority we solve them from left to right

We call the calculate method of the chosen operator and replace the operator and its operands with the result

We repeat this process until there is only one number left in the list which is the final result


**Class structure**

We created an abstract class called MathOperation which represents a math operation

Each operation has a symbol and a priority and a position and a number of operands  
Each operation also has a calculate method

Two abstract classes inherit from MathOperation

UnaryOperation represents an operation that needs one operand and can appear before or after it

BinaryOperation represents an operation that needs two operands and appears between them

Each operator class inherits from one of these classes and has its own symbol and priority and its own calculate method

This makes it easier to add new operators without changing the main algorithm

**Add operator**
To add a new operator, create a class that inherits from UnaryOperation or BinaryOperation,
define its symbol, priority and position, implement the calculate method,
add the operator to the dictionary.

**The three types of minus**

We check the previous element in the list to decide which type of minus to use

Subtraction appears after a number or a closing parenthesis or a postfix operator

For example 5-3 = 2

Unary minus appears at the beginning of an expression or after an opening parenthesis or another unary minus  
Its priority is lower than power

For example -2^2 = -4

Sign minus appears after a binary operator or after negation or another sign minus  
It has the highest priority

For example 2+-2^2 = 6


**Operator priorities from highest to lowest**

7 Sign minus  
6 Negation (~) and Factorial (!) and Digit sum (#)  
5 Maximum ($) and Minimum (&) and Average (@)  
4 Modulo (%)  
3 Power (^)  
2½ Unary minus  
2 Multiplication (*) and Division (/)  
1 Addition (+) and Subtraction (-)


**Error handling**
We created three error classes that inherit from CalculatorInputError so we can catch them all in one except block
for each case of syntax error -CalculatorInputError  InvalidCharacterError  InvalidNumberError InvalidExpressionError

The CalculationProcess class manages the calculation process and catches errors that can happen during each step

The calculator checks for invalid expressions and numbers and unknown characters

It also handles cases such as division by zero and results that are too large

If an error happens the calculator shows a matching error message and allows the user to enter another expression
