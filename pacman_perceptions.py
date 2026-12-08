import game_engine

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


# ============================================================
# =============== NEW PERCEPTIONS (AGENT A) ================
# ============================================================

Fr = 27  # Food reaction distance
GBr = 9  # Blinky reaction distance
GPr = 9  # Pinky reaction distance
GIr = 3  # Inky reaction distance
GCr = 3  # Clyde reaction distance

# Lookup tables to use the provided perceptions with any direction
_WALL = {'up': wall_up, 'down': wall_down, 'left': wall_left, 'right': wall_right}
_DOT = {'up': dot_up, 'down': dot_down, 'left': dot_left, 'right': dot_right}

# Offset of one step in each direction
_STEP = {'up': (0, -1), 'down': (0, 1), 'left': (-1, 0), 'right': (1, 0)}

def W(game_state, d):
    """
    Checks for a wall in the adjacent cell.

    Args:
        game_state (dict): Current game state.
        d (str): 'up', 'down', 'left' or 'right'.

    Returns:
        bool: True if the neighbouring cell is a wall.
    """
    return _WALL[d](game_state)


def F(game_state, d):
    """
    Checks for food within Fr cells in a straight line.

    Args:
        game_state (dict): Current game state.
        d (str): 'up', 'down', 'left' or 'right'.

    Returns:
        bool: True if a pellet or power pellet is seen.
    """
    return _DOT[d](game_state, Fr + 1)


def _ghost_named(game_state, d, name, distance):
    """
    Looks for a specific ghost in a straight line from Pac-Man.

    The search stops at walls and at the edge of the map.

    Args:
        game_state (dict): Current game state.
        d (str): 'up', 'down', 'left' or 'right'.
        name (str): 'Blinky', 'Pinky', 'Inky' or 'Clyde'.
        distance (int): Number of cells to search.

    Returns:
        bool: True if that ghost is found and not frightened.
    """
    
    pacman = game_state['pacman']
    dx, dy = _STEP[d]

    # Check each cell in direction d, from the nearest to the farthest
    for n in range(1, distance + 1):

        # Update the coordinates to the cell n steps away from Pac-Man
        x, y = pacman['x'] + dx * n, pacman['y'] + dy * n

        # Stop at the edge of the map
        if not (0 <= x < game_state['grid_size'][0] and 0 <= y < game_state['grid_size'][1]):
            break

        # Stop at a wall
        if game_state['grid'][y][x] == game_engine.WALL:
            break

        # Check whether the wanted ghost is in this cell and is not scared
        for ghost in game_state['ghosts']:
            if ghost['name'] == name and ghost['alive'] and not ghost['scared'] \
                    and ghost['x'] == x and ghost['y'] == y:
                return True
    
    # Not found within the distance   
    return False


def GB(game_state, d):
    """
    Checks for Blinky within GBr cells in a straight line.

    Args:
        game_state (dict): Current game state.
        d (str): 'up', 'down', 'left' or 'right'.

    Returns:
        bool: True if Blinky is seen and not frightened.
    """
    return _ghost_named(game_state, d, 'Blinky', GBr)


def GP(game_state, d):
    """
    Checks for Pinky within GPr cells in a straight line.

    Args:
        game_state (dict): Current game state.
        d (str): 'up', 'down', 'left' or 'right'.

    Returns:
        bool: True if Pinky is seen and not frightened.
    """
    return _ghost_named(game_state, d, 'Pinky', GPr)


def GI(game_state, d):
    """
    Checks for Inky within GIr cells in a straight line.

    Args:
        game_state (dict): Current game state.
        d (str): 'up', 'down', 'left' or 'right'.

    Returns:
        bool: True if Inky is seen and not frightened.
    """
    return _ghost_named(game_state, d, 'Inky', GIr)


def GC(game_state, d):
    """
    Checks for Clyde within GCr cells in a straight line.

    Args:
        game_state (dict): Current game state.
        d (str): 'up', 'down', 'left' or 'right'.

    Returns:
        bool: True if Clyde is seen and not frightened.
    """
    return _ghost_named(game_state, d, 'Clyde', GCr)

# ============================================================
# ============================================================
# ============================================================


# ============================================================
# =============== NEW PERCEPTIONS (AGENT B) ==================
# ============================================================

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
                    count += 1

            visibility += 1
    return count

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
                    count += 1

            visibility += 1
    return count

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
                    count += 1
            visibility += 1
    return count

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
                    count += 1
            visibility += 1
    return count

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
                count += 1
            elif game_state['grid'][pacman['y'] - visibility][pacman['x']] == game_engine.POWER_PELLET:
                count += 5
            visibility += 1
    return count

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
                count += 1
            elif game_state['grid'][pacman['y'] + visibility][pacman['x']] == game_engine.POWER_PELLET:
                count += 5
            visibility += 1
    return count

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
                count += 1
            elif game_state['grid'][pacman['y']][pacman['x'] - visibility] == game_engine.POWER_PELLET:
                count += 5
            visibility += 1
    return count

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
                count += 1
            elif game_state['grid'][pacman['y']][pacman['x'] + visibility] == game_engine.POWER_PELLET:
                count += 5
            visibility += 1
    return count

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
                    count += 1
            visibility += 1
    return count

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
                    count += 1
            visibility += 1
    return count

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
                    count += 1
            visibility += 1
    return count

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
                    count += 1
            visibility += 1
    return count

def current_direction(game_state):
    return game_state['pacman']['direction']

# ============================================================
# ============================================================
# ============================================================
