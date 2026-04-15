# Main Entry Point - Orchestrates all learning modules
import sys
import os

# Add current directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from day1.basics import (
    lesson_variables,
    myNewFunc,
    my_collectionsTest,
    lesson_collections,
    lesson_string_operations,
    lesson_type_conversion,
    exercise_create_profile
)

def main():
    # """Main program - runs lessons"""
    # print("\n" + "="*60)
    # print("PYTHON LEARNING - 2-3 DAY ACCELERATED COURSE")
    # print("="*60)
    # print("From: Flutter/Dart Developer → Python Specialist")
    
    # # Run all Day 1 lessons
    # print("\n📚 DAY 1: PYTHON FUNDAMENTALS")
    # print("-" * 60)
    
    # lesson_variables()
    # myNewFunc()
    my_collectionsTest()

    # lesson_collections()
    # lesson_string_operations()
    # lesson_type_conversion()
    # exercise_create_profile()
    
    # print("\n" + "="*60)
    # print("✅ Day 1 Complete! You learned:")
    # print("   ✓ Variables & Data Types")
    # print("   ✓ Collections (List, Tuple, Dict, Set)")
    # print("   ✓ String Operations")
    # print("   ✓ Type Conversion")
    # print("="*60)

if __name__ == "__main__":
    main()