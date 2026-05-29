import math

radius = float(input("enter the radius of the circle: "))
area = pow(radius,  2) * math.pi 
circumference = radius * math.pi * 2 

print(f"the circumference of the circle is : {round (circumference,  2)}")
print(f"the area  of the circle is {round(area,  2)}")

#a = float(input("enter the length of side A: "))
#b = float(input("the measure of side B: "))
#c =  math.sqrt(pow(a,  2) + pow(b,  2))

#print(f"the length of side C is: {round(c,  2)}")