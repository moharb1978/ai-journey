def get_grade(mark):
    if mark < 0 or mark > 100:
      return "invalid mark"
    elif mark >= 90:
      return "Excellent"
    elif mark >= 75:
      return "Good"
    elif mark >= 50:
      return "pass"
    else:
      return "fail"
   

while True:
    try:
        mark = int(input("What is your grade (0-100)? "))
        print("your grade is", get_grade(mark))
        break
    except ValueError:
      print("Please enter a number, not text")