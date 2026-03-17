s = "hello world"

print("Uppercase:", s.upper())
print("Lowercase:", s.lower())
print("Strip:", s.strip())
print("Split:", s.split())
print("Join:", " ".join(s.split()))
print("Find:", s.find("world"))
print("Replace:", s.replace("world", "python"))
print("Starts with:", s.startswith("hello"))
print("Ends with:", s.endswith("world"))
print("Count:", s.count("l"))

print("Is alpha:", s.isalpha())
print("Is digit:", s.isdigit())
print("Is alphanumeric:", s.replace(" ", "").isalnum())
print("Is lower:", s.islower())
print("Is upper:", s.isupper())
print("Is title:", s.istitle())
print("Swap case:", s.swapcase())
print("Title:", s.title())


print("reversed_s",s[::-1])
print("reversed_s","".join(reversed(s)))


s_num = "123"
print("Zfill:", s_num.zfill(5))
print("Right justify:", s.rjust(15))
print("Left justify:", s.ljust(15))
print("Center:", s.center(15))
