name = input("please enter your name: ")
roll_NO = int(input("please enter your roll NO: "))
grade  = input("enter your class: ")
 
 #marks
Hindi = int(input("enter ur Hindi marks out of 100: "))
English = int(input("enter ur English  marks marks out of 100: "))
Maths = int(input("enter ur Maths marks marks out of 100: "))
science = int(input("enter ur science marks marks out of 100: "))
sst = int(input("enter ur sst marks marks out of 100: "))

#passing marks = 33

if Hindi > 33 :
    print("pass in hindi ")
else :
    print("fail in hindi")

if English > 33 :
    print("pass in English ")
else :
    print("fail in English")

if Maths > 33 :
    print("pass in Maths ")
else :
    print("fail in Maths")

if  science > 33 :
    print("pass in science ")
else :
    print("fail in science")

if  sst > 33 :
    print("pass in sst ")
else :
    print("fail in sst")

result = (Maths + science + Hindi + English + sst)/ 500 * 100
print(f"over all percentage {round(result,  2)}")
if result > 33:
    print("PASS🎉")
