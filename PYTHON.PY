#TASK1
A=4
print(type(A))
B=3.5
print(type(B))
C='you'
print(type(C))
D=True
print(type(D))
#TASK2
float_num=19.99
int_num=int(float_num)
print(int_num, "type: ", type(int_num))
int_num=50
str_num=str(int_num)
print(str_num, 'type: ', type(str_num))
str_num=50
float_num=float(str_num)
print(float_num, 'type: ', type(float_num))
#TASK3
name=input('enter your first and last name? ')
print(f'Hello, {name}!')
#TASK4
#age=20`
#print('you are' + age + 'years old!')    #wrong`
age=20
print('you are', age, 'year old!')   #correct
#because we cant add int and str
#TASK5
Letter=input('enter your favorite letter? ')
count=int(input('how many times should your favorite letter be repeated? '))
print((Letter + ' ')*count)
#TASK6
#print('hello      #syntaxterror
#int('abc')      #valueerror
#'age'+10        #typeerror