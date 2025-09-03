import random

def rollDice(faces, probabilities):
    return random.choices(faces, probabilities)[0]

def gameSnakesLaddersSimulation(face, prob, ladder_pos, snake_pos):
    finish = 100
    curr_pos = 1
    roll_count = 0
    max_rolls = 1000


    while curr_pos < finish and roll_count < max_rolls:
        roll = rollDice(face, prob)
        roll_count += 1
        temp_pos = curr_pos + roll
        if temp_pos > finish:
            # Don't move if the roll goes beyond finish
            temp_pos = curr_pos
        curr_pos = temp_pos
        if curr_pos in ladder_pos:
            curr_pos = ladder_pos[curr_pos]
        elif curr_pos in snake_pos:
            curr_pos = snake_pos[curr_pos]

    return roll_count if curr_pos >= finish else None


def gameSnakesLaddersBoarConfiguration(data):
    # die faces
    n = 6 
    # Number of game simulation
    S_game = 5000

    result = []

    face = [1,2,3,4,5,6]
    probabilities = data['prob_face']

    ladders_num = data['ladders_num']
    ladder_pos = {}
    for i in range(ladders_num):
        start,end = data['positions_ladders'][i]
        ladder_pos[start] = end

    snakes_num = data['snakes_num']
    snake_pos = {}
    for i in range(snakes_num):
        start,end = data['positions_snakes'][i]
        snake_pos[start] = end

    for _ in range(S_game):
        res = gameSnakesLaddersSimulation(face, probabilities,ladder_pos, snake_pos)
        if res is not None:  # Only append the result if the game reached square #100
            result.append(res)

    if result:
        avg_die_rolls = round(sum(result) / len(result))

    return avg_die_rolls


if __name__ == '__main__':
    random.seed(42) 
    T = int(input())
    test_data = []
    
    for _ in range(T):
        prob_face = [float(face) for face in input().split(',')]
        ladders_num, snakes_num = map(int,input().split(','))
        positions_ladders = [tuple(map(int, pair.split(','))) for pair in input().split()]
        positions_snakes = [tuple(map(int, pair.split(','))) for pair in input().split()]
        test_data.append({'prob_face': prob_face, 'ladders_num':ladders_num,'positions_ladders':positions_ladders, 'snakes_num':snakes_num, 'positions_snakes':positions_snakes})
        
    # num of die rolls to move from 1 to 100
    print("Answer: ")
    for t in range(T):
        die_roll_num = gameSnakesLaddersBoarConfiguration(test_data[t])   
        print(die_roll_num)

        

    