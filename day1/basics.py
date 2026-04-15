"""
DAY 1 - PYTHON BASICS
Lesson 1: Variables, Data Types, and String Formatting
"""

# ============================================================================
# 1. VARIABLES & DATA TYPES
# ============================================================================

def lesson_variables():
    """Learn about Python variables and data types"""
    print("\n" + "="*50)
    print("LESSON 1: VARIABLES & DATA TYPES")
    print("="*50)
    
    # Strings
    name = "Hafeez"  # Python infers the type automatically
    print(f"✓ String: name = '{name}'")
    
    # Numbers
    age = 25
    height = 5.6
    print(f"✓ Integer: age = {age}")
    print(f"✓ Float: height = {height}")
    
    # Booleans
    is_learning = True
    is_tired = False
    print(f"✓ Boolean: is_learning = {is_learning}, is_tired = {is_tired and 'Yes' or 'No'}")
    
    # None (like null in Dart)
    result = None
    print(f"✓ None: result = {result}")
    
    return {"name": name, "age": age}



def myNewFunc():

    print("this is kind a kickstart")
    name = "Butt head"
    name2 = "Beavis"
    company = "cartoon Net. studio"
    episodes_duration = 60
    is_funny = True
    print(f"Names are \n{{FirstName: {name}, LastName: {name2}}}\n Company: {company}, \n Episodes Duration: {episodes_duration}, \n Is Funny: {is_funny}")

def lesson_collections():
    """Learn about Python collections (List, Tuple, Dict, Set)"""
    print("\n" + "="*50)
    print("LESSON 2: COLLECTIONS")
    print("="*50)
    
    # List (mutable - can change)
    fruits = ["Apple", "Banana", "Orange"]
    print(f"✓ List: {fruits}")
    fruits.append("Mango")
    print(f"  After append: {fruits}")
    
    # Tuple (immutable - cannot change)
    coordinates = (10, 20)
    print(f"✓ Tuple: {coordinates}")
    # coordinates[0] = 15  # ❌ This would cause an error
    
    # Dictionary (key-value pairs)
    person = {
        "name": "Hafeez",
        "age": 25,
        "city": "New York"
    }
    print(f"✓ Dictionary: {person}")
    print(f"  Access by key: person['name'] = {person['name']}")
    
    # Set (unique values only)
    unique_numbers = {1, 2, 3, 3, 2, 1}
    print(f"✓ Set: {unique_numbers}")  # Duplicates removed
    
    return fruits, person

def my_collectionsTest():
    """Learn about Python collections (List, Tuple, Dict, Set)"""

    my_list = [1, 2, 3]
    print(f"Original List: {my_list}")
    my_list.append(4)
    print(f"After Append: {my_list}")
    school = {
        "name": "Greenwood High",
        "location": "California",
        "students": 500
    }
    print(f"School Dictionary: {school} , Name: {school['name']}")

    numbers = [2, 43, 12, 18, 2, 12]
    print(f"List Numbers: {numbers}")

    # return my_list, school, numbers

def lesson_string_operations():
    """Learn string manipulation"""
    print("\n" + "="*50)
    print("LESSON 3: STRING OPERATIONS")
    print("="*50)
    
    text = "Python is Amazing"
    
    # String methods
    print(f"✓ Original: {text}")
    print(f"✓ Uppercase: {text.upper()}")
    print(f"✓ Lowercase: {text.lower()}")
    print(f"✓ Replace: {text.replace('Amazing', 'Awesome')}")
    print(f"✓ Split: {text.split()}")
    
    # String formatting
    name = "Flutter"
    version = 3.0
    print(f"✓ f-string: {name} version {version}")
    print("✓ .format(): {} version {}".format(name, version))


def lesson_type_conversion():
    """Learn type casting"""
    print("\n" + "="*50)
    print("LESSON 4: TYPE CONVERSION")
    print("="*50)
    
    # String to Integer
    age_str = "25"
    age_int = int(age_str)
    print(f"✓ String to Int: '{age_str}' → {age_int}")
    
    # Integer to String
    year = 2026
    year_str = str(year)
    print(f"✓ Int to String: {year} → '{year_str}'")
    
    # String to Float
    price_str = "19.99"
    price_float = float(price_str)
    print(f"✓ String to Float: '{price_str}' → {price_float}")
    
    # Convert to Boolean
    print(f"✓ bool(0) = {bool(0)}")  # False
    print(f"✓ bool(1) = {bool(1)}")  # True
    print(f"✓ bool('') = {bool('')}")  # False
    print(f"✓ bool('text') = {bool('text')}")  # True


# Exercise for learner
def exercise_create_profile():
    """Exercise: Create a user profile"""
    print("\n" + "="*50)
    print("EXERCISE: CREATE A USER PROFILE")
    print("="*50)
    
    # TODO: Complete this exercise
    # Create a dictionary with your information:
    # - name (string)
    # - age (integer)
    # - languages (list)
    # - is_developer (boolean)
    # Then print each field
    
    profile = {
        "name": "Your Name",
        "age": 0,
        "languages": ["Dart", "Python"],
        "is_developer": True
    }
    
    print(f"Name: {profile['name']}")
    print(f"Age: {profile['age']}")
    print(f"Languages: {profile['languages']}")
    print(f"Is Developer: {profile['is_developer']}")


# When this file is run directly
if __name__ == "__main__":
    lesson_variables()
    lesson_collections()
    lesson_string_operations()
    lesson_type_conversion()
    exercise_create_profile()
