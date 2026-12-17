import re

s = "My contact number is 7776882225"
result = re.findall(r'\d+', s)
print(result)


s2 = "Python is powerful language"
print(re.findall("Python",s2))
print(re.findall("lan",s2))



s3 = "a aaaa aaaaaaa b bb a b abb   aaaaa bb"
print(re.findall(r"a*",s3)) # zero or more occurrence
print(re.findall(r"a+",s3)) # one or more occurrence
print(re.findall(r"a?",s3)) # zero or one occurrence


s4 = "Python123 Java456 C++"
print(re.findall(r"[A-Z]",s4))
print(re.findall(r"[0-9]",s4))
print(re.findall(r"[A-Za-z]+",s4))
