import random 

# print(random.choice(["ram","hari","sita"]))
# for i in range(3):
#     print(random.randint(10,20))

members=[["Rupesh","puntu"],"Aarti","Aadarsh"]
leader=random.choice(members)
print("The leader: \n",leader)

# Dice 
#     -roll() =tuple of two random values 
    
import random 

class Dice:
    def roll(self):
        first=random.randint(1,6)
        second=random.randint(1,6)
        return (first,second)
    
    
dice=Dice()
print(dice.roll()  )
    