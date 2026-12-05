import game_engine
import pygame
import pacman_perceptions
import random
import numpy as np

DISTANCE = 10

available_directions = {
    'up': {
        'wall': pacman_perceptions.wall_up,
        'dots': pacman_perceptions.count_dots_up,
        'ghosts': pacman_perceptions.count_ghosts_up,
        'frightened': pacman_perceptions.count_ghosts_frightened_up,
        'opposite': 'down'
    },
    'right': {
        'wall': pacman_perceptions.wall_right,
        'dots': pacman_perceptions.count_dots_right,
        'ghosts': pacman_perceptions.count_ghosts_right,
        'frightened': pacman_perceptions.count_ghosts_frightened_right,
        'opposite': 'left'
    },
    'left': {
        'wall': pacman_perceptions.wall_left,
        'dots': pacman_perceptions.count_dots_left,
        'ghosts': pacman_perceptions.count_ghosts_left,
        'frightened': pacman_perceptions.count_ghosts_frightened_left,
        'opposite': 'right'
    },
    'down': {
        'wall': pacman_perceptions.wall_down,
        'dots': pacman_perceptions.count_dots_down,
        'ghosts': pacman_perceptions.count_ghosts_down,
        'frightened': pacman_perceptions.count_ghosts_frightened_down,
        'opposite': 'up'
    }
}

def keyboard_controller(game_state):
    direction = None
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game_state['running'] = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                direction = 'up'
            elif event.key == pygame.K_DOWN:
                direction = 'down'
            elif event.key == pygame.K_LEFT:
                direction = 'left'
            elif event.key == pygame.K_RIGHT:
                direction = 'right'
                
    pacman = game_state['pacman']
    grid = game_state['grid']
    grid_size = game_state['grid_size']
    
    if (direction is None and not game_engine.PACMAN_CONTINUOUS_MOTION) or direction in game_engine.get_valid_directions((pacman['x'],pacman['y']), grid, grid_size):
        pacman['previous_direction'] = pacman['direction']
        pacman['direction'] = direction
            
    elif direction is not None and direction not in game_engine.get_valid_directions((pacman['x'],pacman['y']), grid, grid_size):
        #pacman['previous_direction'] = pacman['direction']
        pacman['next_direction'] = direction
        
    elif direction is None and game_engine.PACMAN_CONTINUOUS_MOTION and pacman['next_direction'] in game_engine.get_valid_directions((pacman['x'],pacman['y']), grid, grid_size):
        pacman['previous_direction'] = pacman['direction']

        pacman['direction'] = pacman['next_direction']
        pacman['next_direction'] = None
        
def random_walk(agent, game_state):
    grid = game_state['grid']
    grid_size = game_state['grid_size']
    directions = game_engine.get_valid_directions((agent['x'],agent['y']), grid, grid_size)
    if len(directions)>1 and agent['direction'] is not None and game_engine.opposite_direction(agent['direction']) in directions:
        directions.remove(game_engine.opposite_direction(agent['direction']))

    agent['direction'] = random.choice(directions)
    

def stationary_agent(ghost, game_state):
    pass
    
#ACTIONS
def up(game_state):
    game_engine.set_pacman_direction(game_state,'up')
    
def down(game_state):
    game_engine.set_pacman_direction(game_state,'down')
    
def left(game_state):
    game_engine.set_pacman_direction(game_state,'left')
    
def right(game_state):
    game_engine.set_pacman_direction(game_state,'right')
    
#---TP1---    
def pacman_reactive_agent(game_state):
    scores = {}

    for direction, perceptions in available_directions.items():
        scores[direction] = __calculate_score(game_state, perceptions)

    best_score = max(scores.values())

    if best_score <= 0:
        threshold = best_score
    else:
        # threshold = best_score * 0.80
        threshold = best_score


    best_directions = []

    for direction in available_directions:
        if scores[direction] >= threshold:
            best_directions.append(direction)

    current_direction = pacman_perceptions.current_direction(game_state)

    if current_direction in best_directions:
        best_direction = current_direction
    else:
        best_direction = best_directions[0]

        opposite = available_directions[current_direction]['opposite']

        no_reverse = []
        for direction in best_directions:
            if direction != opposite:
                no_reverse.append(direction)
        best_direction = (no_reverse or best_directions)[0]

    if best_direction == 'up':
        up(game_state)
    elif best_direction == 'right':
        right(game_state)
    elif best_direction == 'left':
        left(game_state)
    elif best_direction == 'down':
        down(game_state)

def blinky_agent(ghost, game_state):
    #moves towards pacman
    pacman = game_state['pacman']
    grid = game_state['grid']
    grid_size = game_state['grid_size']


    directions = game_engine.get_valid_directions((ghost['x'],ghost['y']), grid, grid_size)    
    op = game_engine.opposite_direction(ghost['direction'])
    if len(directions)>1 and op in directions:    
        directions.remove(op)
    
    curr_pos = (ghost['x'],ghost['y'])
    best_pos = game_engine.compute_new_pos(curr_pos, directions[0])
    best_dist = game_engine.manhattan_distance(best_pos, (pacman['x'],pacman['y']))
    best_dir = directions[0]
    
    for dir in directions:
        cand_pos = game_engine.compute_new_pos(curr_pos, dir)
        cand_dist = game_engine.manhattan_distance(cand_pos, (pacman['x'],pacman['y']))
        
        if cand_dist < best_dist:
            best_dist = cand_dist
            best_pos = cand_pos
            best_dir = dir
    ghost['direction'] = best_dir
    
    
def pinky_agent(ghost, game_state):
    #moves to 4 cells in front of pacman
    pacman = game_state['pacman']
    grid = game_state['grid']
    grid_size = game_state['grid_size']

    target_pos = game_engine.compute_new_pos((pacman['x'],pacman['y']), pacman['direction'], 4)

    directions = game_engine.get_valid_directions((ghost['x'],ghost['y']), grid, grid_size)    
    op = game_engine.opposite_direction(ghost['direction'])
    if len(directions)>1 and op in directions:    
        directions.remove(op)
    
    curr_pos = (ghost['x'],ghost['y'])
    best_pos = game_engine.compute_new_pos(curr_pos, directions[0])
    best_dist = game_engine.manhattan_distance(best_pos, target_pos)
    best_dir = directions[0]
    
    for dir in directions:
        cand_pos = game_engine.compute_new_pos(curr_pos, dir)
        cand_dist = game_engine.manhattan_distance(cand_pos, target_pos)
        
        if cand_dist < best_dist:
            best_dist = cand_dist
            best_pos = cand_pos
            best_dir = dir
    ghost['direction'] = best_dir

    
def inky_agent(ghost, game_state):
    random_walk(ghost, game_state)
    
def clyde_agent(ghost, game_state):
    #moves towards pacman if far, otherwise moves randomly
    pacman = game_state['pacman']
    dist = game_engine.manhattan_distance((ghost['x'],ghost['y']), (pacman['x'],pacman['y']))
    if dist > 5:
        blinky_agent(ghost, game_state)
    else:
        random_walk(ghost, game_state)
    


def run_away_from_pacman(ghost, game_state):
    pacman = game_state['pacman']
    grid = game_state['grid']
    grid_size = game_state['grid_size']


    directions = game_engine.get_valid_directions((ghost['x'],ghost['y']), grid, grid_size)    
    op = game_engine.opposite_direction(ghost['direction'])
    if len(directions)>1 and op in directions:    
        directions.remove(op)
        
    curr_pos = (ghost['x'],ghost['y'])
    best_pos = game_engine.compute_new_pos(curr_pos, directions[0])
    best_dist = game_engine.manhattan_distance(best_pos, (pacman['x'],pacman['y']))
    best_dir = directions[0]
    
    for dir in directions:
        cand_pos = game_engine.compute_new_pos(curr_pos, dir)
        cand_dist = game_engine.manhattan_distance(cand_pos, (pacman['x'],pacman['y']))
        
        if cand_dist > best_dist:
            best_dist = cand_dist
            best_pos = cand_pos
            best_dir = dir
    ghost['direction'] = best_dir

def get_neighbours(s, valid_positions):
    valid_neighbours = []
    xs, ys = valid_positions[s]
    for x in (xs-1, xs, xs+1):
        for y in (ys-1, ys, ys+1):
            if (x, y) in valid_positions:
                valid_neighbours.append(valid_positions.index((x,y)))
    return valid_neighbours


def __calculate_score(game_state, perceptions):

    if perceptions['wall'](game_state):
        return float('-inf')

    dots = perceptions['dots'](game_state, DISTANCE)
    ghosts = perceptions['ghosts'](game_state, DISTANCE)
    frightened = perceptions['frightened'](game_state, DISTANCE)

    score = dots - 15 * ghosts + 5 * frightened 
    return score