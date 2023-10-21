import plotly.express as px
import numpy as np
import re
import pandas as pd

def find_matching_parentheses(expression):
    stack = []
    matching_parentheses = []
    for i, char in enumerate(expression):
        if char == '(':
            stack.append(i + 1)
        elif char == ')':
            if stack:
                matching_parentheses.append((stack.pop(), i + 1))

    return matching_parentheses

expression = "()(())((()))"
matching_parentheses = find_matching_parentheses(expression)

print("Input expression:", expression)
print("Matching parentheses:")
matching_parentheses.sort()
for match in matching_parentheses:
    print(f"({match[0]},{match[1]})", end=' ')
