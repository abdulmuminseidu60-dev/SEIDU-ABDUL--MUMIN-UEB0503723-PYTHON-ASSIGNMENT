s='Hello'
print(s.lower())
s='here'
print(s)
s='LOVELY'
print(s.lower())
h='HeLLo WoRLd'
print(h[0].lower()+h[1].upper()+h[2:4].lower()+h[4].upper()+' '+h[6].lower()+h[7].upper()+h[8:10].lower()+h[10].upper())
d='HelloWorld'
print(d[1:5]+d[6:10])
def count_upper_lower(s):
    upper=0
    lower=0
    for char in s:
        if char.isupper():
            upper+=1
        elif char.islower():
            lower+=1
    return upper, lower
s='EngiNEEr'
upper, lower=count_upper_lower(s)
print(f'uppercase:{upper}, lowercase:{lower}')
import re
def remove_non_letters(input_string):
    return re.sub(r'[^a-zA-Z]','',input_string)
input_str='Data-Driven@2025!'
output_str=remove_non_letters(input_str)
print(output_str)
a=3
b=4
c=5
print(float(b-a+c))

