print('='*50)
print('Student Grade Management System'.center(50))
print('='*50)

students=[]
names=[]
rolls=[]
marks=[]

n=int(input('Enter Total Number of Students:'))
for i in range (n):
    print(f'Enter Student {i+1} Details')
    name=(input('Enter Student Name:'))
    roll=(int(input('Enter Student Roll:')))
    m1=float(input('Enter Subject 1 Marks:'))
    m2=float(input('Enter Subject 2 Marks:'))
    m3=float(input('Enter Subject 3 Marks:'))
    m4=float(input('Enter Subject 4 Marks:'))
    m5=float(input('Enter Subject 5 Marks:'))
    
    mark=[m1,m2,m3,m4,m5]
    
    names.append(name)
    rolls.append(roll)
    marks.append(mark)
            
    total=sum(mark)
    percentage=(total/500)*100
    grade=''
    if percentage>90:
        grade+='A+'
    elif percentage>80:
        grade+='A'
    elif percentage>70:
        grade+='B'
    elif percentage>60:
        grade+='C'
    elif percentage>50:
        grade+='D'
    elif percentage>40:
        grade+='E'
    else:
        grade+='F'
        
    status='pass' if percentage>40 else 'fail'
    student_details={'names':name,
                     'rolls':roll,
                     'marks':mark,
                     'total':total,
                     'percentage':percentage,
                     'grade':grade,
                     'status':status
                     
                     }
    
    students.append(student_details)
    
print(students)  

print('='*50)
print('Grade Report')
print('='*50)

for s in students:
    print('name:',s['names'])
    print('roll:',s['rolls'])
    print('marks:',s['marks'])
    print('total:',s['total'],'|','percentage:',s['percentage'])
    print('grade:',s['grade'],'|','status:',s['status'])
    
    print('-'*50)

print('='*50)
print('class statistics'.center(50))
print('='*50)
total_pass=0
total_fail=0
total_percentage=[]

for s in students:
    if s['status']=='pass':
        total_pass+=1
    elif s['status']=='fail':
        total_fail+=1
    total_percentage.append(s['percentage'])
class_average=sum(total_percentage)/len(total_percentage)
highest_percentage=max(total_percentage)
lowest_percentage=min(total_percentage)

print(f'Total students:')
print(f'passed:',total_pass)
print(f'failed:',total_fail)


print(f'class average:{class_average:.2f}%')
print(f'highest percentage:{max(total_percentage):.2f}'"%")
print(f'lowest percentage:{min(total_percentage):.2f}'"%")

print('='*50)
print('Top Performers')
print('='*50)


for i in range(min(3,len(students))):
    highest=students[0]
    temp=students.copy()
    for s in students:
        if float(s['percentage'])> float(highest['percentage']):
            highest=s
    print(i+1,highest['names'],highest['percentage'])
 
    
print('\n'+ '='* 50)
print('Subject Wise Analysis')
print('='*50)

for i in range(5):
    total=0
    for s in students:
        total+=s['marks'][i]
    
    average=total/len(students)
    print('subject',i+1,'average',round(average,2))
    


print('='*50)
choice=input('\n search for a student?(y/n):'.lower())

if choice=='y':
    search=input('enter name or roll number:').strip()
    
    found=False
    for s in students:
        if (s['names'].lower()==search.lower() or s['rolls']==search):
            print('\nstudent found')
            print('name:',s['names'])
            print('roll:',s['rolls'])
            print('percentage:',s['percentage'],'%')
            print('grade:',s['grade'])
            print('status:',s['status'])
            
            found=True
    if found==False:
        print('student not found')
        
print('\nthank you for using the system!')