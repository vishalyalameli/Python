
# Slicing 
word = "amazing"

print(word[1:6:2]) # mzn

# Why — step by step
# Python strings are zero-indexed:
# a m a z i n g → indices 0 1 2 3 4 5 6. (first index is 0). 
# Python documentation

# The slice word[1:6:2] has three parts: start:stop:step:

# start = 1 → begin at index 1 (the character 'm').

# stop = 6 → go up to but not including index 6 (so indices considered are 1,2,3,4,5). The stop index is exclusive. 
# Python documentation

# step = 2 → take every 2nd character from the chosen range: that picks indices 1, 3, and 5. (because 1 + 2 = 3, 3 + 2 = 5). 
# digitalocean.com

# Characters at those indices: index 1 → 'm', index 3 → 'z', index 5 → 'n'. So the result is the string: "mzn".