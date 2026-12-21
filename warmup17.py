def count_lines(path):
   with open(path, encoding="utf-8") as f:
    
    counts = 0
    for row in f:
      counts = counts + 1
    
    return  counts
    
    # 1. افتح الملف
    # 2. عدّ الأسطر
    # 3. أعد العدد بـ return
   
print(count_lines("orders.csv"))
print(count_lines("bad_orders.csv"))




