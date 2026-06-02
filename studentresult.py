class FailException(Exception):
    pass

try:
    marks = int(input("Enter Marks: "))

    if marks < 0 or marks > 100:
        raise ValueError("Invalid Marks")

    if marks < 35:
        raise FailException("Student Failed")

except ValueError as exception:
    print(exception)

except FailException as exception:
    print(exception)

else:
    print("Student Passed")

finally:
    print("Result Processing Completed")