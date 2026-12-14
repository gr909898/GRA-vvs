import random
#подбирать и удалять объекты
props = ['sword', 'health potion', 'sick potion']
keyflag = 0
hp = 100
#1 - пусто; 2 - сундук; 3 - монстр; 4 - ловушка; 5 - ключ; 6 - портал
rooms = [1, 2, 3, 4, 5, 6]
roomsw = ['nothing', 'chest','monster','trap','key','portal']
inventory = []
labyrinth = [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]
curr_pos = [0, 0]
for i in range (0, 3):
    for ii in range(0, 4):
        labyrinth[i][ii] = random.choice(rooms)
#labyrinth[0][0] = [1]

def move(inp1, inp2):
    movement = str(input())
    #curr_pos = ''
    if movement == 'up':
        if inp1 == 0:
            print('You cannot go any higher')
        else:
            curr_pos[0] = inp1-1
    if movement == 'down':
        if inp1 == 2:
            print('You cannot go any lower')
        else:
            curr_pos[0] = inp1+1
    if movement == 'left':
        if inp2 == 0:
            print('There is no room om the left')
        else:
            curr_pos[1] = inp2-1
    if movement == 'right':
        if inp2 == 3:
            print('There is no room on the right')
        else:
            curr_pos[1] = inp2+1
            print(f"{inp2+1}")
    
#print(labyrinth)
print('You are very lucky to end up in the mystery labyrinth. Welcome. Your position is (0, 0) out of (2, 3). Where would you like to go?')
#print(curr_pos)

while(hp>0):
    print('Your position is (' + str(curr_pos[0]) + ', ' + str(curr_pos[1]) + ').')
    move(curr_pos[0], curr_pos[1])
    room = labyrinth[curr_pos[0]][curr_pos[1]]
    
    print('There is ' + 'a'*(room-1 != 0) + ' ' + roomsw[room-1])
    
    if room == 4:
        hp = hp - 20
        print('Your hp is now ' + str(hp))
    if room == 5:
        print('You get a key')
        keyflag = 1
    if room == 6:
        if keyflag:
            print('You managed to get out')
            break
        else:
            print('You do not have the key, you cannot get out')
    if room == 2:
        inventory.append(random.choice(props))
        print('You get a ' + inventory[-1])
        if 'health potion' in inventory:
            hp += 30
            hp = hp%100
            print('Your hp is now ' + str(hp))
            inventory[inventory.index('health potion')] = ''
        if 'sick potion' in inventory:
            hp -= 30
            print('Your hp is now ' + str(hp))
            inventory[inventory.index('health potion')] = ''
    if room ==3:
        if 'sword' in inventory:
            print('You defeat a monster')
        else:
            hp -= 50
            print('You cannot fight the monster wo a sword. Your hp is now ' + str(hp))
        
    
    if not(room == 3 and 'sword' not in inventory):
        labyrinth[curr_pos[0]][curr_pos[1]] = 1

    
print('The end')    
