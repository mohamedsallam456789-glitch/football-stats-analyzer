import numpy as np

players=np.array(["Salah","Haaland","Mbappe","Kane","Vinicius"])

# Goals, Assists, Matches
stats=np.array([
    [28,14,32],
    [36,7,35],
    [30,10,31],
    [27,12,33],
    [18,16,33]
])


print("Players:- ")
#print(players)
for i in players:
    print(i)

print("-"*100)

print("\nTop Scorer: ",players[np.argmax(stats[:,0])],f"({np.max(stats[:,0])})","Goals")

print("\nTop Assists: ",players[np.argmax(stats[:,1])],f"({np.max(stats[:,1])})","Assists")

print("\nTop Matches: ",players[np.argmax(stats[:,2])],f"({np.max(stats[:,2])})","Matches")

print("\nAverage goals: ",np.mean(stats[:,0]),"Goals")

print("\nAverage Assists: ",np.mean(stats[:,1]),"Assists")

print("\nTotal Goals: ",np.sum(stats[:,0]),"Goals")

print("\nTotal Assists: ",np.sum(stats[:,1]),"Assists")

print("-"*100)

print("Players with goals > 25\n")

for i in players[stats[:,0]>25]:
    print(i)

print("-"*100)

print("Players with Assists > 10\n")

for i in players[stats[:,1]>10]:
    print(i)

print("-"*100)

print("Total Contributions:- ")

x=0
for i in players:
    print(i,"     =>  ",stats[x,0]+stats[x,1])
    x+=1

print("Best Contributions: ",players[np.argmax(stats[:,0]+stats[:,1])],f"({np.max(stats[:,0]+stats[:,1])})","")

print("-"*100)

print("Goal per day:- ")

y=0
for i in players:
    print(i,"    =>  ",stats[y,0]/stats[y,2])
    y+=1
    
print("Best Goals per match: ",players[np.argmax(stats[:,0]/stats[:,2])],f"({np.max(stats[:,0]/stats[:,2])})","Goal per match")




