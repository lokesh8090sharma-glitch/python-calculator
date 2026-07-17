choice=0
while(choice!=5):
 print(" slect the operation you want to perform")
 print(" 1. Addition")
 print(" 2. Subtraction")
 print(" 3. Multiplication")
 print(" 4. Division")
 print(" 5. Exit")
 print(" 6. flot division")
 print(" 7. Area of Circle")
 print(" 8. Area of Square")
 print(" 9. Area of Rectangle")
 print(" 10. power of any number")
 choice=int(input("Enter your choice: "))
 if choice==1:
      a=int(input("Enter a number: "))
      b=int(input("Enter b number: "))
      print("the addition of a and b is ",a+b)
 if choice==2:
       a=int(input("Enter a number: "))
       b=int(input("Enter b number: "))
       print("the subtraction of a and b is ",a-b)
 if choice==3:
     a=int(input("Enter a number: "))
     b=int(input("Enter b number: "))
     print(" the multiplication of a and b is ",a*b)
 if choice==4:
     a=int(input("Enter a number: "))
     b=int(input("Enter b number: "))
     print("the division of a and b is ",a/b)
 if choice==6:
   print("flot division",a//b)
 if choice==7:
     r=int(input("Enter the radius of the circle: "))
     print("The area of the circle is ",3.14*r*r)
 if choice==8:
     s=int(input("Enter the side of the square: "))
     print("The area of the square is ",s*s)
 if choice==9:
     l=int(input("Enter the length of the rectangle: "))
     w=int(input("Enter the width of the rectangle: "))
     print("The area of the rectangle is ",l*w)
 if choice==10:
     A=int(input("give the number jiski power nikani hai ")) 
     B=int(input("given the power of a"))
     print("power",A**B)
    