
# Stack Class
class Stack:
    # Constructor
    def __init__(self):
        # Create an empty list to store dropped courses
        self.items = []
    # Add a dropped course to the stack
    def push(self, course):
        self.items.append(course)
    # Remove the last dropped course
    def pop(self):
        # Check if the stack is empty
        if len(self.items) == 0:
            print("No dropped course to restore.")
            return None
        return self.items.pop()
    # Check if the stack is empty
    def is_empty(self):
        return len(self.items) == 0

# Student Node Class
class Student:
    # Constructor
    def __init__(self, reg_no, name, programme):
        # Store student details
        self.reg_no = reg_no
        self.name = name
        self.programme = programme

        # Store the student's registered courses
        self.courses = []

        # Keep track of the number of registered courses
        self.num_courses = 0

        # Create a stack for dropped courses
        self.dropped_courses = Stack()

        # Pointer to the next student
        self.next = None

# Singly Linked List Class
class StudentList:
    # Constructor
    def __init__(self):

        # The list is empty at the beginning
        self.head = None
    # Register a new student
    def register_student(self, reg_no, name, programme):
        # Create a new student node
        new_student = Student(reg_no, name, programme)
       # If this is the first student
        if self.head is None:
            self.head = new_student
            return

        # Move to the last student
        current = self.head

        while current.next is not None:
            current = current.next

        # Add the student at the end of the list
        current.next = new_student
