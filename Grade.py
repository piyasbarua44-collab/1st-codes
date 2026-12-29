def main(): 
    marks = get_marks() 
    print(all_grade(marks)) 

def get_marks():
  # Collect names and marks until the user types 'done'.
    marks = {} 
    while True: 
        name = input("Name: ") 
        if name.lower() == "done": 
            break
        marks[name] = get_mark()
    return marks 

def get_mark(): 
  # Keep asking until the user enters a mark from 0 to 100.
    while True: 
        try: 
            mark = int(input("Mark: ")) 
            if 0 <= mark <= 100:
                return mark
            print("Enter a number between 0 and 100")
        except ValueError: 
            print("Enter a number")

def grade(mark):
  # Convert the marks to grades.
    if mark >= 80:
        return "A"
    if mark >= 60:
        return "B"
    if mark >= 40:
        return "C"
    else:
        return "F"

def all_grade(marks):
  # Return a dictionary of names and grades.
    result = {}
    for name, mark in marks.items(): 
        result[name] = grade(mark) 
    return result

main() 
