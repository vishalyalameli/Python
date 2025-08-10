s = set()

s.add(20)
s.add(20.0)
s.add('20') # length of s after this operation

print(s)     #  {20, '20'}  IMP 
print(len(s))   # 2  lentgth


# in python 1== 1.0 is it true   and java also same 

# ✅ Key takeaway:

# Java:

# int = 32-bit integer

# float = 32-bit floating point

# double = 64-bit floating point

# 1.0 → double by default

# Python:

# int = arbitrary precision integer

# float = 64-bit floating point (C double)

# 1.0 → float (but actually double precision internally)