# Q3. Encapsulation — Student class
# Create a Student class with three internal attributes: _name, _roll_no, and _marks.

# Write getters to read each value and setters to update it.
# Your setters should enforce these rules:
# - The name cannot be empty or contain only spaces.
# - The roll number must be between 1 and 100, inclusive.
# - Marks cannot be negative.
# If a value is invalid, reject it without changing the existing value. 
# Make sure the same rules apply when you create a student.

class Student:
    def __init__(self, name, roll_no, marks):
        self.set_name(name)
        self.set_roll_no(roll_no)
        self.set_marks(marks)

   