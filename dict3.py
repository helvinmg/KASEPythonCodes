d={"a":1,"b":2,"c":3}
for key in d:
   print(key,d[key])

print(d.values())
v=list(d.values())#need to convert to list to use ind values
print(v[0])
for value in d.values():
   print(value)

print(d.items())

for item in d.items():
   print(item)

for key,value in d.items():
   print(key,value)
