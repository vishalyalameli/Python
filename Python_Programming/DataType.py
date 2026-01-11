#Integer
#Float
#String
#Boolean

Cost_Of_brikc = 10.5
# Print() function 
"""
use of the print function   
"""

# String Formating
'''
f String , .format method
'''
print(f"cost of brikc per unit is {Cost_Of_brikc}")

#logging   IMP   and install library using pip install loguru
'''
it is used actually for that  debug  the large number of code  then it will help and  show  line number 
'''
from loguru import logger
logger.info(f"cost of  bricks  per unit  is {Cost_Of_brikc}")

'''
E:\Python_New\Python_Programming>py DataType.py       
cost of brikc per unit is 10.5
2026-01-11 19:06:16.852 | INFO     | __main__:<module>:23 - cost of  bricks  per unit  is 10.5

'''

