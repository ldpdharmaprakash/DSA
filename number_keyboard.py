def strvalidation(string1):
    mainstring="0123456789"
    validate=""
    if(len(string1) == 10):
        print(string1)
        for i in mainstring:
            k=0
            for j in string1:
                if(j ==  i):
                    k=1
                    break            
            if(k==0):
                validate+=i
        if(validate!=""):
            print(f" enter the valied string {validate} is missing from the string: {string1}")
            string1=str(input("enter the string in 10 digit  0-9 : "))
            strvalidation(string1)
    else:
        print(f" enter the valied string it must be in 10 digits but {string1} has  {len(string1)} digit")
        string1=str(input("enter the string in 10 digit  0-9 : "))
        strvalidation(string1)
    
string1=str(input("enter the first string in 10 digit  0-9 : "))
strvalidation(string1)
string2=str(input("enter the second string  0-9 : "))
l=0
d=0
s=0
for a in range(0,len(string2),1):
    l=0
    if(a==0):
        p=string1.find(string2[a])
        l=p-d
    else:
        l=string1.find(string2[a-1])- string1.find(string2[a])
        
    if(l<0):
        l=l*-1
    s+=l
print( "step :",s) 

    
    
    
