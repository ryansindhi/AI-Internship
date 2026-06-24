str1 = "abc"
str2 = "111"
str3 = "12d"
str4 = "  kajshgd  "
strl = ["Luke","I","am","your","father"]
n = 3

#String concatenation and repetition
print (str1+str2)
print (str1*3)

#Case
print (str1.title())
print (str1.upper())
print (str1.lower())

#Methods for type
print (str1.isalpha())
print (str2.isnumeric())
print (str3.isalnum())

#Strip
print (str4.strip())

#Split
print (str1.split("b"))

#Join
print (" ".join(strl))

#In
print ("a" in str1)

#Find
print (str1.find("b"))

#Count
print (str2.count("1"))

#Replace
print (str1.replace("b", "HAHAHAHAHAHAHA"))