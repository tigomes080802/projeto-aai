import game_engine

PELLET_WEIGHT = 1
POWER_PELLET_WEIGHT = 5
GHOST_WEIGHT = 15
FRIGHTENED_WEIGHT = 2

def ghost_up(game_state, range=1):
    pacman = game_state['pacman']
        
    visibility = 0
    while(visibility < range):
        ##check how far we can see. This is limited by both range and walls
        if pacman['y'] - visibility < 0 or game_state['grid'][pacman['y'] - visibility][pacman['x']] == game_engine.WALL:
            break
        else:
            for ghost in game_state['ghosts']:
                if ghost['alive'] and ghost['y'] == pacman['y'] - visibility and ghost['x'] == pacman['x']:
                    return True
                    
            visibility += 1
    return False

def count_ghosts_up(game_state, range=1):
    pacman = game_state['pacman']

    count = 0
    visibility = 0
    while(visibility < range):
        ##check how far we can see. This is limited by both range and walls
        if pacman['y'] - visibility < 0 or game_state['grid'][pacman['y'] - visibility][pacman['x']] == game_engine.WALL :
            break
        else:
            for ghost in game_state['ghosts']:
                if ghost['alive'] and not ghost['scared'] and ghost['y'] == pacman['y'] - visibility and ghost['x'] == pacman['x']:
                    count -= GHOST_WEIGHT * (range - visibility)

            visibility += 1
    return count

def ghost_down(game_state, range=1):
    pacman = game_state['pacman']
    
    visibility = 0
    while(visibility < range):
        ##check how far we can see. This is limited by both range and walls
        if pacman['y'] + visibility >= game_state['grid_size'][1] or game_state['grid'][pacman['y'] + visibility][pacman['x']] == game_engine.WALL:
            break
        else:
            for ghost in game_state['ghosts']:
                if ghost['alive'] and ghost['y'] == pacman['y'] + visibility and ghost['x'] == pacman['x']:
                    return True

            visibility += 1
    return False

def count_ghosts_down(game_state, range=1):
    pacman = game_state['pacman']

    count = 0
    visibility = 0
    while(visibility < range):
        ##check how far we can see. This is limited by both range and walls
        if pacman['y'] + visibility >= game_state['grid_size'][1] or game_state['grid'][pacman['y'] + visibility][pacman['x']] == game_engine.WALL:
            break
        else:
            for ghost in game_state['ghosts']:
                if ghost['alive'] and not ghost['scared'] and ghost['y'] == pacman['y'] + visibility and ghost['x'] == pacman['x']:
                    count -= GHOST_WEIGHT * (range - visibility)

            visibility += 1
    return count

def ghost_left(game_state, range=1):
    pacman = game_state['pacman']
    
    visibility = 0
    while(visibility < range):
        ##check how far we can see. This is limited by both range and walls
        if pacman['x'] - visibility < 0 or game_state['grid'][pacman['y']][pacman['x'] - visibility] == game_engine.WALL:
            break
        else:
            for ghost in game_state['ghosts']:
                if ghost['alive'] and ghost['y'] == pacman['y']  and ghost['x'] == pacman['x']- visibility:
                    return True
            visibility += 1
    return False

def count_ghosts_left(game_state, range=1):
    pacman = game_state['pacman']

    count = 0
    visibility = 0
    while(visibility < range):
        ##check how far we can see. This is limited by both range and walls
        if pacman['x'] - visibility < 0 or game_state['grid'][pacman['y']][pacman['x'] - visibility] == game_engine.WALL:
            break
        else:
            for ghost in game_state['ghosts']:
                if ghost['alive'] and not ghost['scared'] and ghost['y'] == pacman['y'] and ghost['x'] == pacman['x'] - visibility:
                    count -= GHOST_WEIGHT * (range - visibility)
            visibility += 1
    return count

def ghost_right(game_state, range=1):
    pacman = game_state['pacman']
    
    visibility = 0
    while(visibility < range):
        ##check how far we can see. This is limited by both range and walls
        if pacman['x'] + visibility >= game_state['grid_size'][0] or game_state['grid'][pacman['y']][pacman['x'] + visibility] == game_engine.WALL:
            break
        else:
            for ghost in game_state['ghosts']:
                if ghost['alive'] and ghost['y'] == pacman['y']  and ghost['x'] == pacman['x'] + visibility:
                    return True
            visibility += 1
    return False

def count_ghosts_right(game_state, range=1):
    pacman = game_state['pacman']

    count = 0
    visibility = 0
    while(visibility < range):
        ##check how far we can see. This is limited by both range and walls
        if pacman['x'] + visibility >= game_state['grid_size'][0] or game_state['grid'][pacman['y']][pacman['x'] + visibility] == game_engine.WALL:
            break
        else:
            for ghost in game_state['ghosts']:
                if ghost['alive'] and not ghost['scared'] and ghost['y'] == pacman['y'] and ghost['x'] == pacman['x'] + visibility:
                    count -= GHOST_WEIGHT * (range - visibility)
            visibility += 1
    return count

def dot_up(game_state, range=1):
    pacman = game_state['pacman']
    
    visibility = 0
    while(visibility < range):
        ##check how far we can see. This is limited by both range and walls
        if pacman['y'] - visibility < 0 or game_state['grid'][pacman['y'] - visibility][pacman['x']] == game_engine.WALL:
            break
        else:
            if game_state['grid'][pacman['y']-visibility][pacman['x']] == game_engine.DOT or game_state['grid'][pacman['y']-visibility][pacman['x']] == game_engine.POWER_PELLET:
                return True
            visibility += 1
    return False

def count_dots_up(game_state, range=1):
    pacman = game_state['pacman']

    count = 0
    visibility = 0
    while(visibility < range):
        ##check how far we can see. This is limited by range, walls and ghosts
        if pacman['y'] - visibility < 0 or game_state['grid'][pacman['y'] - visibility][pacman['x']] == game_engine.WALL:
            break
        else:
            if game_state['grid'][pacman['y'] - visibility][pacman['x']] == game_engine.DOT:
                count += PELLET_WEIGHT * (range - visibility)
            elif game_state['grid'][pacman['y'] - visibility][pacman['x']] == game_engine.POWER_PELLET:
                count += POWER_PELLET_WEIGHT * (range - visibility)
            visibility += 1
    return count

def dot_down(game_state, range=1):
    pacman = game_state['pacman']
    
    visibility = 0
    while(visibility < range):
        ##check how far we can see. This is limited by both range and walls
        if pacman['y'] + visibility >= game_state['grid_size'][1] or game_state['grid'][pacman['y'] + visibility][pacman['x']] == game_engine.WALL:
            break
        else:
            if game_state['grid'][pacman['y']+visibility][pacman['x']] == game_engine.DOT or game_state['grid'][pacman['y']+visibility][pacman['x']] == game_engine.POWER_PELLET:
                return True
            visibility += 1
    return False

def count_dots_down(game_state, range=1):
    pacman = game_state['pacman']

    count = 0
    visibility = 0
    while(visibility < range):
        ##check how far we can see. This is limited by both range and walls
        if pacman['y'] + visibility >= game_state['grid_size'][1] or game_state['grid'][pacman['y'] + visibility][pacman['x']] == game_engine.WALL:
            break
        else:
            if game_state['grid'][pacman['y'] + visibility][pacman['x']] == game_engine.DOT:
                count += PELLET_WEIGHT * (range - visibility)
            elif game_state['grid'][pacman['y'] + visibility][pacman['x']] == game_engine.POWER_PELLET:
                count += POWER_PELLET_WEIGHT * (range - visibility)
            visibility += 1
    return count

def dot_left(game_state, range=1):
    pacman = game_state['pacman']
    
    visibility = 0
    while(visibility < range):
        ##check how far we can see. This is limited by both range and walls
        if pacman['x'] - visibility < 0 or game_state['grid'][pacman['y']][pacman['x'] - visibility] == game_engine.WALL:
            break
        else:
            if game_state['grid'][pacman['y']][pacman['x'] - visibility] == game_engine.DOT or game_state['grid'][pacman['y']][pacman['x'] - visibility] == game_engine.POWER_PELLET:
                return True
            visibility += 1
    return False

def count_dots_left(game_state, range=1):
    pacman = game_state['pacman']

    count = 0
    visibility = 0
    while(visibility < range):
        ##check how far we can see. This is limited by both range and walls
        if pacman['x'] - visibility < 0 or game_state['grid'][pacman['y']][pacman['x'] - visibility] == game_engine.WALL:
            break
        else:
            if game_state['grid'][pacman['y']][pacman['x'] - visibility] == game_engine.DOT:
                count += PELLET_WEIGHT * (range - visibility)
            elif game_state['grid'][pacman['y']][pacman['x'] - visibility] == game_engine.POWER_PELLET:
                count += POWER_PELLET_WEIGHT * (range - visibility)
            visibility += 1
    return count

def dot_right(game_state, range=1):
    pacman = game_state['pacman']
    
    visibility = 0
    while(visibility < range):
        ##check how far we can see. This is limited by both range and walls
        if pacman['x'] + visibility >= game_state['grid_size'][0] or game_state['grid'][pacman['y']][pacman['x'] + visibility] == game_engine.WALL:
            break
        else:
            if game_state['grid'][pacman['y']][pacman['x'] + visibility] == game_engine.DOT or game_state['grid'][pacman['y']][pacman['x'] + visibility] == game_engine.POWER_PELLET:
                return True
            visibility += 1
    return False

def count_dots_right(game_state, range=1):
    pacman = game_state['pacman']

    count = 0
    visibility = 0
    while(visibility < range):
        ##check how far we can see. This is limited by both range and walls
        if pacman['x'] + visibility >= game_state['grid_size'][0] or game_state['grid'][pacman['y']][pacman['x'] + visibility] == game_engine.WALL:
            break
        else:
            if game_state['grid'][pacman['y']][pacman['x'] + visibility] == game_engine.DOT:
                count += PELLET_WEIGHT * (range - visibility)
            elif game_state['grid'][pacman['y']][pacman['x'] + visibility] == game_engine.POWER_PELLET:
                count += POWER_PELLET_WEIGHT * (range - visibility)
            visibility += 1
    return count

def ghost_frightened_up(game_state, range=1):
    pacman = game_state['pacman']
    
    visibility = 0
    while(visibility < range):
        ##check how far we can see. This is limited by both range and walls
        if pacman['y'] - visibility < 0 or game_state['grid'][pacman['y'] - visibility][pacman['x']] == game_engine.WALL:
            break
        else:
            for ghost in game_state['ghosts']:
                if ghost['alive'] and ghost['scared'] and ghost['y'] == pacman['y'] - visibility and ghost['x'] == pacman['x']:
                    return True
            visibility += 1
    return False

def count_ghosts_frightened_up(game_state, range=1):
    pacman = game_state['pacman']

    count = 0
    visibility = 0
    while(visibility < range):
        ##check how far we can see. This is limited by both range and walls
        if pacman['y'] - visibility < 0 or game_state['grid'][pacman['y'] - visibility][pacman['x']] == game_engine.WALL:
            break
        else:
            for ghost in game_state['ghosts']:
                if ghost['alive'] and ghost['scared'] and ghost['y'] == pacman['y'] - visibility and ghost['x'] == pacman['x']:
                    count += FRIGHTENED_WEIGHT * (range - visibility)
            visibility += 1
    return count

def ghost_frightened_down(game_state, range=1):
    pacman = game_state['pacman']
        
    visibility = 0
    while(visibility < range):
        ##check how far we can see. This is limited by both range and walls
        if pacman['y'] + visibility >= game_state['grid_size'][1] or game_state['grid'][pacman['y'] + visibility][pacman['x']] == game_engine.WALL:
            break
        else:
            for ghost in game_state['ghosts']:
                if ghost['alive'] and ghost['scared'] and ghost['y'] == pacman['y'] + visibility and ghost['x'] == pacman['x']:
                    return True

            visibility += 1
    return False

def count_ghosts_frightened_down(game_state, range=1):
    pacman = game_state['pacman']

    count = 0
    visibility = 0
    while(visibility < range):
        ##check how far we can see. This is limited by both range and walls
        if pacman['y'] + visibility >= game_state['grid_size'][1] or game_state['grid'][pacman['y'] + visibility][pacman['x']] == game_engine.WALL:
            break
        else:
            for ghost in game_state['ghosts']:
                if ghost['alive'] and ghost['scared'] and ghost['y'] == pacman['y'] + visibility and ghost['x'] == pacman['x']:
                    count += FRIGHTENED_WEIGHT * (range - visibility)
            visibility += 1
    return count

def ghost_frightened_left(game_state, range=1):
    pacman = game_state['pacman']
    
    
    visibility = 0
    while(visibility < range):
        ##check how far we can see. This is limited by both range and walls
        if pacman['x'] - visibility < 0 or game_state['grid'][pacman['y']][pacman['x'] - visibility] == game_engine.WALL:
            break
        else:
            for ghost in game_state['ghosts']:
                if ghost['alive'] and ghost['scared'] and ghost['y'] == pacman['y']  and ghost['x'] == pacman['x']- visibility:
                    return True
            visibility += 1
    return False

def count_ghosts_frightened_left(game_state, range=1):
    pacman = game_state['pacman']

    count = 0
    visibility = 0
    while(visibility < range):
        ##check how far we can see. This is limited by both range and walls
        if pacman['x'] - visibility < 0 or game_state['grid'][pacman['y']][pacman['x'] - visibility] == game_engine.WALL:
            break
        else:
            for ghost in game_state['ghosts']:
                if ghost['alive'] and ghost['scared'] and ghost['y'] == pacman['y'] and ghost['x'] == pacman['x'] - visibility:
                    count += FRIGHTENED_WEIGHT * (range - visibility)
            visibility += 1
    return count

def ghost_frightened_right(game_state, range=1):
    pacman = game_state['pacman']
        
    visibility = 0
    while(visibility < range):
        ##check how far we can see. This is limited by both range and walls
        if pacman['x'] + visibility >= game_state['grid_size'][0] or game_state['grid'][pacman['y']][pacman['x'] + visibility] == game_engine.WALL:
            break
        else:
            for ghost in game_state['ghosts']:
                if ghost['alive'] and ghost['scared'] and ghost['y'] == pacman['y']  and ghost['x'] == pacman['x'] + visibility:
                    return True
            visibility += 1
    return False

def count_ghosts_frightened_right(game_state, range=1):
    pacman = game_state['pacman']

    count = 0
    visibility = 0
    while(visibility < range):
        ##check how far we can see. This is limited by both range and walls
        if pacman['x'] + visibility >= game_state['grid_size'][0] or game_state['grid'][pacman['y']][pacman['x'] + visibility] == game_engine.WALL:
            break
        else:
            for ghost in game_state['ghosts']:
                if ghost['alive'] and ghost['scared'] and ghost['y'] == pacman['y'] and ghost['x'] == pacman['x'] + visibility:
                    count += FRIGHTENED_WEIGHT * (range - visibility)
            visibility += 1
    return count

def wall_up(game_state):
    pacman = game_state['pacman']
    
    if pacman['y'] == 0 or game_state['grid'][pacman['y'] - 1][pacman['x']] == game_engine.WALL:
        return True
    return False

def wall_down(game_state):
    pacman = game_state['pacman']
    
    if pacman['y'] == game_state['grid_size'][1]-1 or game_state['grid'][pacman['y'] + 1][pacman['x']] == game_engine.WALL:
        return True
    return False

def wall_left(game_state):
    pacman = game_state['pacman']
    
    if pacman['x'] == 0 or game_state['grid'][pacman['y']][pacman['x'] - 1] == game_engine.WALL:
        return True
    return False

def wall_right(game_state):
    pacman = game_state['pacman']
    
    if pacman['x'] == game_state['grid_size'][0]-1 or game_state['grid'][pacman['y']][pacman['x'] + 1] == game_engine.WALL:
        return True
    return False

def current_direction(game_state):
    return game_state['pacman']['direction']
