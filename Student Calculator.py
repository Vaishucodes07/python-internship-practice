a = int(input("Enter your name: "))
s1 = ("Enter your marks in sub1: ")
s2 = ("Enter your marks in sub2: ")
s3 = ("Enter your marks in sub3: ")
Total = s1 + s2 + s3
print("Total marks: ", Total)
Average = Total / 3
print("Average marks: ", Average)
if Average >= 90:
    print("Grade A")
elif Average >= 75:
    print("Grade B")
elif Average >= 60:
    print("Grade C")
elif Average >= 35:
    print("Grade D")
else:
    print("Fail")

  







        
