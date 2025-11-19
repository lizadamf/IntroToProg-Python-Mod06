# ------------------------------------------------------------------------------------------ #
# Title: Assignment06_Starter
# Desc: This assignment demonstrates using functions
# with structured error handling
# Change Log: (Who, When, What)
#   RRoot,1/1/2030,Created Script
#   MLizada,11/18/2025,Updated Script
# ------------------------------------------------------------------------------------------ #
import json


# -------------------------- CONSTANTS ------------------------------------------------------ #
MENU: str = '''
---- Course Registration Program ----
  Select from the following menu:  
    1. Register a Student for a Course.
    2. Show current data.  
    3. Save data to a file.
    4. Exit the program.
----------------------------------------- 
'''
FILE_NAME: str = "Enrollments.json"


# -------------------------- VARIABLES ------------------------------------------------------ #
students: list = []  # a table of student data
menu_choice: str = ''  # Hold the choice made by the user.


# -------------------------- PROCESSING -------------------------------------------------------- #
class FileProcessor:
    """
    A collection of processing layer functions that work with Json files

    ChangeLog: (Who, When, What)
    MLizada,11/18/2025,Created Class
    """
    pass

    @staticmethod
    def read_data_from_file(file_name: str, student_data: list):
        """ This function reads data from a JSON file

        ChangeLog: (Who, When, What)
        MLizada,11/18/2025,Created Function

        :return: string with student first name, last name, and course name
        """
        try:
            file = open(file_name, "r")
            student_data = json.load(file)
            file.close()
        except FileNotFoundError as e:
            IO.output_error_messages("Text file must exist before running this script!", e)
        except Exception as e:
            IO.output_error_messages("There was a non-specific error!", e)
        finally:
            file.close()
        return student_data

    @staticmethod
    def write_data_to_file(file_name: str, student_data: list):
        """ This function writes data to a JSON file

        ChangeLog: (Who, When, What)
        MLizada,11/18/2025,Created Function

        :return: None
        """
        try:
            file = open(file_name, "w")
            json.dump(student_data,file,indent=2)
            file.close()
            print("The following data was saved to file:")
            for student in students:
                print(f"{student["FirstName"]},{student["LastName"]},{student["CourseName"]}")
        except TypeError as e:
            IO.output_error_messages("Please check that the data is a valid JSON format", e)
        except Exception as e:
            IO.output_error_messages("There was a non-specific error!", e)
        finally:
            file.close()


# -------------------------- PRESENTATION -------------------------------------------------------- #
class IO:
    """ A collection of presentation layer functions that manage user input and output

    ChangeLog: (Who, When, What)
    MLizada,11/18/2025,Created Class
    """
    pass

    @staticmethod
    def output_error_messages(message: str, error: Exception = None):
        """ This function displays error messages

        ChangeLog: (Who, When, What)
        MLizada,11/18/2025,Created Function
        """
        print(message)
        if error is not None:
            print("-- Technical Error Message -- ")
            print(error, error.__doc__, type(error), sep='\n')

    @staticmethod
    def output_menu(menu: str):
        """ This function displays the menu choice from the user

        ChangeLog: (Who, When, What)
        MLizada,11/18/2025,Created Function
        """
        print(menu)

    @staticmethod
    def input_menu_choice():
        """ This function gets a menu choice from the user

        ChangeLog: (Who, When, What)
        MLizada,11/18/2025,Created Function

        :return: string with the users choice
        """
        choice = "0"
        try:
            choice = input("Please select a menu option: ").strip()
            if choice not in ("1", "2", "3", "4"):
                    raise ValueError("Please enter 1, 2, 3 or 4")
        except Exception as e:
            IO.output_error_messages(e.__str__())
        return choice

    @staticmethod
    def output_student_courses(student_data: list):
        """ This function displays the student data to the user

        ChangeLog: (Who, When, What)
        MLizada,11/18/2025,Created Function

        :return: None
        """
        # Process the data to create and display a custom message
        print("-" * 50)
        for student in student_data:
            print(f"{student["FirstName"]},{student["LastName"]},{student["CourseName"]}")
        print("-" * 50)

    @staticmethod
    def input_student_data(student_data: list):
        """ This function gets the first name, last name, and course name from the user

        ChangeLog: (Who, When, What)
        MLizada,11/18/2025,Created Function

        :return: None
        """
        try:
            # Input the data
            student_first_name = input("Enter students FIRST name: ")
            if not student_first_name.isalpha():
                raise ValueError("The first name should not contain numbers.")

            student_last_name = input("Enter student's LAST name: ")
            if not student_last_name.isalpha():
                raise ValueError("The last name should not contain numbers.")

            try:
                course_name = input("Enter COURSE name: ").strip()
            except ValueError:
                raise ValueError("Course name cannot be empty.")

            student = {"FirstName": student_first_name,
                       "LastName": student_last_name,
                       "CourseName": course_name}
            student_data.append(student)
            print(f"\nStudent has been registered successfully!")

        except ValueError as e:
            IO.output_error_messages("That value is not the correct type of data!", e)
        except Exception as e:
            IO.output_error_messages("There was a non-specific error!", e)
        return student_data


# -------------------------- MAIN PROGRAM LOGIC -------------------------------------------- #
students = FileProcessor.read_data_from_file(file_name=FILE_NAME, student_data=students)

# Repeat the follow tasks
while True:
    IO.output_menu(menu=MENU)

    menu_choice = IO.input_menu_choice()

    if menu_choice == "1":  # Display current data
        IO.input_student_data(student_data=students)
        continue

    elif menu_choice == "2":  # Get new data (and display the change)
        IO.output_student_courses(student_data=students)
        continue

    elif menu_choice == "3":  # Save data in a file
        FileProcessor.write_data_to_file(file_name=FILE_NAME, student_data=students)
        continue

    elif menu_choice == "4":  # End the program
        print("Exiting the program...")
        break  # out of the while loop
