"""
DAY 2 - CONTROL FLOW & FUNCTIONS
Lesson: If/Elif/Else, For/While Loops, Functions
"""

# ============================================================================
# 1. IF / ELIF / ELSE STATEMENTS
# ============================================================================

def lesson_if_statements():
    """Learn conditional logic with if/elif/else"""
    print("\n" + "="*50)
    print("LESSON 1: IF / ELIF / ELSE")
    print("="*50)
    
    # Basic if statement
    age = 25
    if age >= 18:
        print(f"✓ Age {age}: You are an adult")
    
    # If/Else statement
    score = 45
    if score >= 50:
        print(f"✓ Score {score}: PASSED")
    else:
        print(f"✓ Score {score}: FAILED")
    
    # If/Elif/Else statement
    grade_score = 85
    if grade_score >= 90:
        grade = "A"
    elif grade_score >= 80:
        grade = "B"
    elif grade_score >= 70:
        grade = "C"
    else:
        grade = "F"
    print(f"✓ Score {grade_score}: Grade {grade}")
    
    # Multiple conditions with AND, OR
    temperature = 25
    humidity = 60
    
    if temperature > 20 and humidity < 80:
        print("✓ Weather is nice!")
    
    if temperature < 0 or temperature > 35:
        print("✓ Extreme temperature!")
    
    # NOT operator
    is_raining = False
    if not is_raining:
        print("✓ No rain, let's go outside!")


def lesson_for_loops():
    """Learn for loops - iterate through collections"""
    print("\n" + "="*50)
    print("LESSON 2: FOR LOOPS")
    print("="*50)
    
    # Loop through a list
    fruits = ["Apple", "Banana", "Orange", "Mango"]
    print("✓ Fruits:")
    for fruit in fruits:
        print(f"  - {fruit}")
    
    # Loop with index using range()
    print("✓ Counting 0 to 4:")
    for i in range(5):
        print(f"  {i}")
    
    # Loop with range(start, end, step)
    print("✓ Counting 1 to 10, step 2:")
    for i in range(1, 11, 2):
        print(f"  {i}")
    
    # Loop through dictionary
    person = {"name": "Hafeez", "age": 25, "city": "New York"}
    print("✓ Dictionary items:")
    for key, value in person.items():
        print(f"  {key}: {value}")
    
    # Loop with enumerate (get index and value)
    languages = ["Python", "Dart", "JavaScript"]
    print("✓ Languages with index:")
    for index, language in enumerate(languages):
        print(f"  {index}: {language}")
    
    # Nested loops
    print("✓ Multiplication table (3x3):")
    for i in range(1, 4):
        for j in range(1, 4):
            print(f"  {i}*{j}={i*j}")


def lesson_while_loops():
    """Learn while loops - repeat while condition is true"""
    print("\n" + "="*50)
    print("LESSON 3: WHILE LOOPS")
    print("="*50)
    
    # Simple while loop
    count = 0
    print("✓ Counting 0 to 3:")
    while count < 4:
        print(f"  Count: {count}")
        count += 1  # Increment
    
    # While loop with user input simulation
    attempts = 0
    max_attempts = 3
    print("✓ Login attempts:")
    while attempts < max_attempts:
        print(f"  Attempt {attempts + 1}")
        attempts += 1
    print("  Max attempts reached!")
    
    # Break statement - exit loop early
    print("✓ Finding number 5:")
    num = 0
    while True:
        if num == 5:
            print(f"  Found {num}! Breaking...")
            break
        print(f"  Current: {num}")
        num += 1
    
    # Continue statement - skip to next iteration
    print("✓ Numbers except 3:")
    for i in range(1, 6):
        if i == 3:
            continue  # Skip 3
        print(f"  {i}")


def lesson_functions():
    """Learn defining and calling functions"""
    print("\n" + "="*50)
    print("LESSON 4: FUNCTIONS")
    print("="*50)
    
    # Function with no parameters
    def greet():
        print("✓ Hello, World!")
    
    greet()
    
    # Function with parameters
    def greet_person(name):
        print(f"✓ Hello, {name}!")
    
    greet_person("Hafeez")
    
    # Function with multiple parameters
    def add_numbers(a, b):
        result = a + b
        print(f"✓ {a} + {b} = {result}")
    
    add_numbers(10, 20)
    
    # Function with default parameters
    def greet_with_title(name, title="Mr."):
        print(f"✓ Hello, {title} {name}!")
    
    greet_with_title("Ahmed")  # Uses default "Mr."
    greet_with_title("Fatima", "Ms.")  # Uses custom title
    
    # Function with return statement
    def multiply(a, b):
        return a * b
    
    result = multiply(5, 6)
    print(f"✓ 5 * 6 = {result}")
    
    # Function returning multiple values (as tuple)
    def get_user_info():
        return "Alice", 30, "Engineer"
    
    name, age, job = get_user_info()
    print(f"✓ User: {name}, {age} years old, {job}")
    
    # Function with variable number of arguments (*args)
    def sum_all(*numbers):
        total = 0
        for num in numbers:
            total += num
        return total
    
    print(f"✓ Sum of 1,2,3,4: {sum_all(1, 2, 3, 4)}")
    
    # Function with keyword arguments (**kwargs)
    def print_info(**info):
        for key, value in info.items():
            print(f"  {key}: {value}")
    
    print("✓ Person info:")
    print_info(name="Bob", age=25, city="NYC")


def lesson_lambda_functions():
    """Learn lambda functions - anonymous functions"""
    print("\n" + "="*50)
    print("LESSON 5: LAMBDA FUNCTIONS")
    print("="*50)
    
    # Basic lambda
    square = lambda x: x ** 2
    print(f"✓ Square of 5: {square(5)}")
    
    # Lambda with multiple parameters
    add = lambda x, y: x + y
    print(f"✓ Add 10 + 20: {add(10, 20)}")
    
    # Lambda with map() - apply function to all items
    numbers = [1, 2, 3, 4, 5]
    squared = list(map(lambda x: x ** 2, numbers))
    print(f"✓ Squared numbers: {squared}")
    
    # Lambda with filter() - filter items
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    even = list(filter(lambda x: x % 2 == 0, numbers))
    print(f"✓ Even numbers: {even}")
    
    # Lambda with sorted() - sort with custom key
    students = [("Alice", 85), ("Bob", 92), ("Charlie", 78)]
    sorted_by_score = sorted(students, key=lambda x: x[1], reverse=True)
    print(f"✓ Students by score: {sorted_by_score}")


def lesson_list_comprehension():
    """Learn list comprehensions - elegant way to create lists"""
    print("\n" + "="*50)
    print("LESSON 6: LIST COMPREHENSION")
    print("="*50)
    
    # Basic list comprehension
    squares = [x ** 2 for x in range(1, 6)]
    print(f"✓ Squares 1-5: {squares}")
    
    # With condition
    even_squares = [x ** 2 for x in range(1, 11) if x % 2 == 0]
    print(f"✓ Squares of even numbers: {even_squares}")
    
    # String manipulation
    fruits = ["apple", "banana", "orange"]
    capitalized = [fruit.upper() for fruit in fruits]
    print(f"✓ Capitalized fruits: {capitalized}")
    
    # Nested list comprehension
    matrix = [[i * j for j in range(1, 4)] for i in range(1, 4)]
    print(f"✓ Matrix: {matrix}")


def lesson_dict_comprehension():
    """Learn dictionary comprehensions"""
    print("\n" + "="*50)
    print("LESSON 7: DICT COMPREHENSION")
    print("="*50)
    
    # Basic dict comprehension
    squares_dict = {x: x ** 2 for x in range(1, 6)}
    print(f"✓ Squares dict: {squares_dict}")
    
    # From list to dict
    fruits = ["apple", "banana", "orange"]
    fruit_dict = {fruit: len(fruit) for fruit in fruits}
    print(f"✓ Fruit lengths: {fruit_dict}")
    
    # With condition
    even_squares = {x: x ** 2 for x in range(1, 11) if x % 2 == 0}
    print(f"✓ Even squares dict: {even_squares}")


# ============================================================================
# EXERCISES
# ============================================================================

def exercise_1_if_else():
    """Exercise 1: If/Else - Grade Calculator"""
    print("\n" + "="*50)
    print("EXERCISE 1: GRADE CALCULATOR")
    print("="*50)
    
    # TODO: Create a grade calculator
    # - Get a score (e.g., 88)
    # - If 90-100: A
    # - If 80-89: B
    # - If 70-79: C
    # - If 60-69: D
    # - If < 60: F
    # Print the grade
    
    # YOUR CODE HERE:
    pass


def exercise_2_for_loop():
    """Exercise 2: For Loop - Print Pattern"""
    print("\n" + "="*50)
    print("EXERCISE 2: FOR LOOP - PATTERN")
    print("="*50)
    
    # TODO: Print a triangle pattern
    # *
    # **
    # ***
    # ****
    # *****
    
    # YOUR CODE HERE:
    pass


def exercise_3_while_loop():
    """Exercise 3: While Loop - Count Down"""
    print("\n" + "="*50)
    print("EXERCISE 3: WHILE LOOP - COUNTDOWN")
    print("="*50)
    
    # TODO: Create a countdown from 10 to 1
    # Use while loop
    # Print each number
    
    # YOUR CODE HERE:
    pass


def exercise_4_function():
    """Exercise 4: Function - Calculate Average"""
    print("\n" + "="*50)
    print("EXERCISE 4: CALCULATE AVERAGE")
    print("="*50)
    
    # TODO: Create a function that:
    # - Takes a list of numbers as parameter
    # - Calculates the average
    # - Returns the average
    # Test with [10, 20, 30, 40, 50]
    
    # YOUR CODE HERE:
    pass


def exercise_5_list_comprehension():
    """Exercise 5: List Comprehension - Even Numbers"""
    print("\n" + "="*50)
    print("EXERCISE 5: LIST COMPREHENSION")
    print("="*50)
    
    # TODO: Using list comprehension:
    # - Create a list of numbers 1-20
    # - Filter only even numbers
    # - Multiply each by 2
    # Result should be: [4, 8, 12, 16, 20, 24, 28, 32, 36, 40]
    
    # YOUR CODE HERE:
    pass


def exercise_6_combined():
    """Exercise 6: Combined Challenge - Student Grades"""
    print("\n" + "="*50)
    print("EXERCISE 6: STUDENT GRADES")
    print("="*50)
    
    # TODO: Create a function that:
    # - Takes a list of student dictionaries
    # - Each dict has: {"name": "...", "score": ...}
    # - Calculate average score
    # - Print students with score >= average
    # - Count total passed (score >= 50)
    
    # Example data:
    students = [
        {"name": "Alice", "score": 85},
        {"name": "Bob", "score": 92},
        {"name": "Charlie", "score": 78},
        {"name": "Diana", "score": 95},
        {"name": "Eve", "score": 70},
        {"name": "Frank", "score": 45}
    ]

    check_students_scores(students)


    
    # YOUR CODE HERE:
    pass


def check_students_scores(students):
    total_score = sum(student['score'] for student in students)
    average_score = total_score / len(students)
    
    print(f"✓ Average Score: {average_score:.2f}")
    
    passed_students = [student for student in students if student['score'] >= average_score]
    print("✓ Students with score >= average:")
    for student in passed_students:
        print(f"  - {student['name']} (Score: {student['score']})")
    
    total_passed = sum(1 for student in students if student['score'] >= 50)
    print(f"✓ Total Passed (score >= 50): {total_passed}")

# Run all lessons and exercises
if __name__ == "__main__":
    # Lessons
    lesson_if_statements()
    lesson_for_loops()
    lesson_while_loops()
    lesson_functions()
    lesson_lambda_functions()
    lesson_list_comprehension()
    lesson_dict_comprehension()
    
    # Exercises
    exercise_1_if_else()
    exercise_2_for_loop()
    exercise_3_while_loop()
    exercise_4_function()
    exercise_5_list_comprehension()
    exercise_6_combined()
