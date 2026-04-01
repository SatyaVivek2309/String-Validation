s=input()
flag =True
for i in s:
    if not i.isdigit():
        flag=False
        break
if flag:
    print("Valid")
else:
    print("Invalid")