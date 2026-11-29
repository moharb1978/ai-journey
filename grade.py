mark =int(input("What is your grade enter from 0...100 ? "))
if mark < 0 or mark > 100:
  print("invalid mark") 
elif mark >= 90:
   print("your grade is Excellent") 
elif mark >= 75:
   print("your grade is Good")
elif mark >= 50:
   print("your grade is pass")
else:
   print("your grade is fail")
