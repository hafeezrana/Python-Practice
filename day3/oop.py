"""
DAY 3 - OBJECT-ORIENTED PROGRAMMING (OOP) & FILE HANDLING
Lesson: Classes, Objects, Methods, Inheritance, File I/O, Error Handling
"""

# ============================================================================
# 1. CLASSES & OBJECTS
# ============================================================================

def lesson_classes_and_objects():
    """Learn to create classes and objects"""
    print("\n" + "="*50)
    print("LESSON 1: CLASSES & OBJECTS")
    print("="*50)
    
    # Define a simple class
    class Car:
        # Class attribute (shared by all instances)
        wheels = 4
        
        # Constructor - runs when object is created
        def __init__(self, brand, color, year):
            # Instance attributes
            self.brand = brand
            self.color = color
            self.year = year
        
        # Method - function inside a class
        def info(self):
            return f"{self.color} {self.brand} ({self.year})"
        
        def start_engine(self):
            print(f"✓ {self.brand} engine started!")
    
    # Create objects (instances) from the class
    car1 = Car("Toyota", "Red", 2020)
    car2 = Car("BMW", "Blue", 2022)
    
    print(f"✓ Car 1: {car1.info()}")
    print(f"✓ Car 2: {car2.info()}")
    car1.start_engine()
    print(f"✓ Wheels: {car1.wheels}")


def lesson_inheritance():
    """Learn inheritance - inherit from parent classes"""
    print("\n" + "="*50)
    print("LESSON 2: INHERITANCE")
    print("="*50)
    
    # Parent class
    class Animal:
        def __init__(self, name):
            self.name = name
        
        def speak(self):
            print(f"✓ {self.name} makes a sound")
    
    # Child class inherits from Animal
    class Dog(Animal):
        def speak(self):
            print(f"✓ {self.name} barks: Woof Woof!")
        
        def fetch(self):
            print(f"✓ {self.name} fetches the ball")
    
    class Cat(Animal):
        def speak(self):
            print(f"✓ {self.name} meows: Meow Meow!")
    
    # Create objects
    dog = Dog("Buddy")
    cat = Cat("Whiskers")
    
    dog.speak()
    dog.fetch()
    cat.speak()


def lesson_encapsulation():
    """Learn encapsulation - private attributes and methods"""
    print("\n" + "="*50)
    print("LESSON 3: ENCAPSULATION")
    print("="*50)
    
    class BankAccount:
        def __init__(self, owner, balance):
            self.owner = owner
            self.__balance = balance  # Private attribute (starts with __)
        
        def deposit(self, amount):
            if amount > 0:
                self.__balance += amount
                print(f"✓ Deposited ${amount}")
            else:
                print("✗ Invalid amount")
        
        def withdraw(self, amount):
            if amount > 0 and amount <= self.__balance:
                self.__balance -= amount
                print(f"✓ Withdrew ${amount}")
            else:
                print("✗ Invalid amount or insufficient funds")
        
        def get_balance(self):
            return self.__balance
    
    # Create and use account
    account = BankAccount("Alice", 1000)
    account.deposit(500)
    account.withdraw(200)
    print(f"✓ Balance: ${account.get_balance()}")


def lesson_polymorphism():
    """Learn polymorphism - same method, different behavior"""
    print("\n" + "="*50)
    print("LESSON 4: POLYMORPHISM")
    print("="*50)
    
    class Shape:
        def area(self):
            pass
    
    class Rectangle(Shape):
        def __init__(self, width, height):
            self.width = width
            self.height = height
        
        def area(self):
            return self.width * self.height
    
    class Circle(Shape):
        def __init__(self, radius):
            self.radius = radius
        
        def area(self):
            return 3.14 * self.radius ** 2
    
    # Create objects
    rect = Rectangle(5, 10)
    circle = Circle(3)
    
    # Same method, different results
    print(f"✓ Rectangle area: {rect.area()}")
    print(f"✓ Circle area: {circle.area()}")


def lesson_static_class_methods():
    """Learn static methods and class methods"""
    print("\n" + "="*50)
    print("LESSON 5: STATIC & CLASS METHODS")
    print("="*50)
    
    class MathUtils:
        PI = 3.14
        
        # Static method - doesn't use self or cls
        @staticmethod
        def add(a, b):
            return a + b
        
        @staticmethod
        def multiply(a, b):
            return a * b
        
        # Class method - uses cls (class itself)
        @classmethod
        def get_pi(cls):
            return cls.PI
    
    # Use static methods without creating object
    print(f"✓ 5 + 3 = {MathUtils.add(5, 3)}")
    print(f"✓ 5 * 3 = {MathUtils.multiply(5, 3)}")
    print(f"✓ PI = {MathUtils.get_pi()}")


# ============================================================================
# 2. FILE HANDLING
# ============================================================================

def lesson_read_files():
    """Learn to read files"""
    print("\n" + "="*50)
    print("LESSON 6: READING FILES")
    print("="*50)
    
    # Create a sample file for demonstration
    with open("sample.txt", "w") as file:
        file.write("Line 1: Hello\n")
        file.write("Line 2: World\n")
        file.write("Line 3: Python\n")
    
    # Read entire file
    print("✓ Reading entire file:")
    with open("sample.txt", "r") as file:
        content = file.read()
        print(f"  {repr(content)}")
    
    # Read line by line
    print("✓ Reading line by line:")
    with open("sample.txt", "r") as file:
        for line in file:
            print(f"  {line.strip()}")
    
    # Read all lines as list
    print("✓ All lines as list:")
    with open("sample.txt", "r") as file:
        lines = file.readlines()
        print(f"  {lines}")


def lesson_write_files():
    """Learn to write files"""
    print("\n" + "="*50)
    print("LESSON 7: WRITING FILES")
    print("="*50)
    
    # Write (overwrite if exists)
    print("✓ Writing to file:")
    with open("output.txt", "w") as file:
        file.write("Python is awesome!\n")
        file.write("Day 3 - OOP\n")
    
    # Append to file
    print("✓ Appending to file:")
    with open("output.txt", "a") as file:
        file.write("Learning file I/O\n")
    
    # Read to verify
    print("✓ File contents:")
    with open("output.txt", "r") as file:
        print(f"  {file.read()}")


# ============================================================================
# 3. ERROR HANDLING
# ============================================================================

def lesson_try_except():
    """Learn error handling with try/except"""
    print("\n" + "="*50)
    print("LESSON 8: TRY / EXCEPT / FINALLY")
    print("="*50)
    
    # Basic try/except
    print("✓ Handling division by zero:")
    try:
        result = 10 / 0
    except ZeroDivisionError:
        print("  Cannot divide by zero!")
    
    # Try/Except with multiple exceptions
    print("✓ Handling multiple errors:")
    try:
        numbers = [1, 2, 3]
        print(f"  Element: {numbers[5]}")
    except IndexError:
        print("  Index out of range!")
    except ZeroDivisionError:
        print("  Division error!")
    
    # Try/Except/Else
    print("✓ Try/Except/Else:")
    try:
        age = int("25")
    except ValueError:
        print("  Invalid number!")
    else:
        print(f"  Age is {age}")
    
    # Try/Finally - runs no matter what
    print("✓ Try/Finally:")
    try:
        file = open("sample.txt", "r")
        content = file.read()
        print(f"  File read successfully")
    except FileNotFoundError:
        print("  File not found!")
    finally:
        file.close()
        print("  File closed (finally block)")


def lesson_custom_exceptions():
    """Learn to create custom exceptions"""
    print("\n" + "="*50)
    print("LESSON 9: CUSTOM EXCEPTIONS")
    print("="*50)
    
    # Create custom exception
    class InsufficientBalanceError(Exception):
        pass
    
    class WithdrawMachine:
        def __init__(self, balance):
            self.balance = balance
        
        def withdraw(self, amount):
            if amount > self.balance:
                raise InsufficientBalanceError(f"Only ${self.balance} available")
            self.balance -= amount
            return amount
    
    # Use custom exception
    machine = WithdrawMachine(100)
    
    print("✓ Withdrawing $50:")
    try:
        machine.withdraw(50)
        print(f"  Success! Remaining: ${machine.balance}")
    except InsufficientBalanceError as e:
        print(f"  Error: {e}")
    
    print("✓ Withdrawing $100:")
    try:
        machine.withdraw(100)
    except InsufficientBalanceError as e:
        print(f"  Error: {e}")


# ============================================================================
# 4. WORKING WITH JSON
# ============================================================================

def lesson_json_handling():
    """Learn JSON handling"""
    print("\n" + "="*50)
    print("LESSON 10: JSON HANDLING")
    print("="*50)
    
    import json
    
    # Python dict to JSON string
    student = {
        "name": "Alice",
        "age": 25,
        "courses": ["Python", "Dart"],
        "gpa": 3.8
    }
    
    print("✓ Convert dict to JSON:")
    json_string = json.dumps(student, indent=2)
    print(f"  {json_string}")
    
    # JSON string to Python dict
    print("✓ Convert JSON to dict:")
    json_data = '{"name": "Bob", "age": 30, "city": "NYC"}'
    parsed = json.loads(json_data)
    print(f"  {parsed}")
    print(f"  Name: {parsed['name']}")
    
    # Write JSON to file
    print("✓ Write JSON to file:")
    students = [
        {"name": "Alice", "age": 25},
        {"name": "Bob", "age": 30},
        {"name": "Charlie", "age": 28}
    ]
    with open("students.json", "w") as file:
        json.dump(students, file, indent=2)
    print("  Written to students.json")
    
    # Read JSON from file
    print("✓ Read JSON from file:")
    with open("students.json", "r") as file:
        data = json.load(file)
        for student in data:
            print(f"  - {student['name']}: {student['age']}")


# ============================================================================
# EXERCISES
# ============================================================================

def exercise_1_create_class():
    """Exercise 1: Create Student Class"""
    print("\n" + "="*50)
    print("EXERCISE 1: STUDENT CLASS")
    print("="*50)
    
    # TODO: Create a Student class with:
    # - __init__(name, student_id, gpa)
    # - Method: display_info() - prints all info
    # - Method: update_gpa(new_gpa) - updates GPA
    # Create 2 student objects and test
    
    # YOUR CODE HERE:
    pass


def exercise_2_inheritance():
    """Exercise 2: Employee Inheritance"""
    print("\n" + "="*50)
    print("EXERCISE 2: EMPLOYEE INHERITANCE")
    print("="*50)
    
    # TODO: Create:
    # - Employee class (base): name, salary
    # - Manager class (inherits): Employee + department
    # - Developer class (inherits): Employee + language
    # Create objects and test
    
    # YOUR CODE HERE:
    pass


def exercise_3_file_io():
    """Exercise 3: File I/O - Create Log"""
    print("\n" + "="*50)
    print("EXERCISE 3: FILE I/O - LOG FILE")
    print("="*50)
    
    # TODO: Create a function that:
    # - Takes a message and filename
    # - Appends the message to the file with timestamp
    # - Example: "2024-04-15 10:30:45 - System started"
    # Call it multiple times
    
    # YOUR CODE HERE:
    pass


def exercise_4_error_handling():
    """Exercise 4: Error Handling - Safe Division"""
    print("\n" + "="*50)
    print("EXERCISE 4: ERROR HANDLING")
    print("="*50)
    
    # TODO: Create a function that:
    # - Takes two numbers
    # - Divides first by second
    # - Handles ZeroDivisionError
    # - Handles ValueError (if not a number)
    # - Returns result or error message
    
    # YOUR CODE HERE:
    pass


def exercise_5_json_processing():
    """Exercise 5: JSON Processing"""
    print("\n" + "="*50)
    print("EXERCISE 5: JSON PROCESSING")
    print("="*50)
    
    # TODO: Create a function that:
    # - Creates a list of person dictionaries
    # - Each with: name, age, email, skills (list)
    # - Convert to JSON and save to file
    # - Read back and print formatted
    
    # YOUR CODE HERE:
    pass


def exercise_6_combined_challenge():
    """Exercise 6: Combined Challenge - Book Library"""
    print("\n" + "="*50)
    print("EXERCISE 6: BOOK LIBRARY")
    print("="*50)
    
    # TODO: Create:
    # - Book class: title, author, year
    # - Library class: name, books list
    # - Methods: add_book(), remove_book(), list_books()
    # - Save/load library from JSON file
    # - Handle errors gracefully
    
    # YOUR CODE HERE:
    pass


# Run all lessons and exercises
if __name__ == "__main__":
    # Lessons
    lesson_classes_and_objects()
    lesson_inheritance()
    lesson_encapsulation()
    lesson_polymorphism()
    lesson_static_class_methods()
    lesson_read_files()
    lesson_write_files()
    lesson_try_except()
    lesson_custom_exceptions()
    lesson_json_handling()
    
    # Exercises
    exercise_1_create_class()
    exercise_2_inheritance()
    exercise_3_file_io()
    exercise_4_error_handling()
    exercise_5_json_processing()
    exercise_6_combined_challenge()
