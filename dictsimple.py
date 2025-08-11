d={"a":1,"b":2,"c":3}
#built-in functions
print(d.get("a"))#d["a"]
d.pop("b")#remove pair of given key
print(d)
d2={"d":4,"e":5}
d.update(d2)
print(d)
d3={"c":10,"h":4,"i":5}
d.update(d3)
print(d)
