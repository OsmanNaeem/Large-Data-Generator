# Large Data Generator

A Python project demonstrating iterators, generators, generator expressions, and memory-efficient data processing.

## Project Overview

Large Data Generator is a Python application that generates and processes even numbers within a user-defined range.

It uses Python generators to produce values one at a time instead of storing all generated numbers in a list. This approach helps reduce memory usage when processing large datasets.

## Features

- Generate even numbers using generator functions.
- Generate even numbers using generator expressions.
- Process numbers one at a time using `yield`.
- Calculate the total sum of generated numbers.
- Count the total number of generated even numbers.
- Display the first 10 generated numbers.
- Handle invalid user input.
- Validate the starting and ending range.
- Process large datasets efficiently.

## Python Concepts Used

- Iterators and Iterables
- `iter()` and `next()`
- Generator Functions
- `yield` Keyword
- Generator Expressions
- `for` Loops
- Conditional Statements
- Exception Handling
- Memory-Efficient Data Processing

## Requirements

- Python 3.x
- No external libraries required.

## How to Run

1. Clone this repository:

   ```bash
   git clone https://github.com/OsmanNaeem/Large-Data-Generator.git
   ```

2. Open the project folder:

   ```bash
   cd Large-Data-Generator
   ```

3. Run the Python file:

   ```bash
   python large_data_generator.py
   ```

## Example

**Input:**

- Starting number: 1
- Ending number: 10
- Generation method: 1

**Output:**

```text
First 10 even numbers:
2
4
6
8
10

===== PROCESSING SUMMARY =====
Total even numbers: 5
Sum of even numbers: 30

Data processing completed successfully!
```

## Project Structure

```text
Large-Data-Generator/
│
├── large_data_generator.py
└── README.md
```

## Project Purpose

The purpose of this project is to understand how Python iterators and generators work and how generators can help process large datasets without creating a complete list of values in memory.

##