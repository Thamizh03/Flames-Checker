
print("\tWELCOME TO FLAMES CHECKER")
a=input("ENTER A BOY NAME :")
b=input("ENTER A GIRL NAME:")
a=a.lower()
b=b.lower()
str1=""
str2=""
for i in a: 
    if i==" ":
        continue
    elif i.isalpha():
        str1+=i
    else:
        print("-"*40)
        print("\tonly Alphabets is allowed")
        exit()
for i in b: 
    if i==" ":
        continue
    elif i.isalpha():
        str2+=i
    else:
        print("-"*40)
        print("\tonly Alphabets is allowed")
        exit() 
       
if str1=="" or str2=="":
    print("-"*40)
    print("\tName cannot be empty")
    exit()
elif str1==str2:
    print("-"*40)
    print("\tSame Names Not Allowed") 
    exit()
else:
    print("-"*40)
    print("\t***FLAMES***")
total=len(str1)+len(str2)
for i in str1:
    for j in str2:
        if i==j:
            total-=2
            str1=str1[:(str1.index(j))]+str1[(str1.index(j))+1:]
            str2=str2[:(str2.index(j))]+str2[(str2.index(j))+1:]
            print("Name after removing same Character",str(i),":")
            print("\t"+str1)
            print("\t"+str2) 
            break      
if total==0:
    print("-"*40)
    print("\tInvalid")
    exit()
else:          
    print("-"*40)
flames_count=6
game=["Friend", "Love" , "Affection", "Marriage" , "Enemy", "Sister"]


while flames_count>1:
  flames_ans=total %flames_count
  flames_count=flames_count-1
  if flames_ans==0:
        game.pop()
        continue
  game=(game[flames_ans:])+game[:flames_ans-1]
for i in game:
    print("\t***"+str(i)+"***")