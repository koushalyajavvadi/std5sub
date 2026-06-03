marks=[]
for i in range(5):
    marks.append(int(input("enter marks for subjects(i+1)")))
    total=sum(marks)
    percentage =total/5
    print("Total:",total)
    print("percentage",percentage,"%")