password=input()
cap=False
small=False
num=False
space=True
spec=False
spec_chars='!@#$%^&*-_'
if(len(password)>=8):
    for i in password:
        if(i>='A' and i<='Z'):
            cap=True
        elif(i>='a' and i<='z'):
            small=True
        elif(i>='0' and i<='9'):
            num=True
        elif i in spec_chars:
            spec=True
        else:
            space=False
            break
if(cap&small&num&space&spec)==True:
    print('Valid Password')
else:
    print('Invalid Password')