import heapq


# Initial State and Goal State


initial = (
    (2, 3, 6),
    (1, 5, 0),
    (4, 7, 8)
)

goal = (
    (1, 2, 3),
    (4, 5, 6),
    (7, 8, 0)
)

# Manhattan Distance Heuristic


def heuristic(state):

    goal_pos = {}

    for i in range(3):
        for j in range(3):
            goal_pos[goal[i][j]] = (i, j)

    distance = 0

    for i in range(3):
        for j in range(3):

            tile = state[i][j]

            if tile != 0:
                gx, gy = goal_pos[tile]
                distance += abs(i - gx) + abs(j - gy)

    return distance



def neighbors(state):

    for i in range(3):
        for j in range(3):
            if state[i][j] == 0:
                x, y = i, j

    moves = [(-1,0),(1,0),(0,-1),(0,1)]

    result = []

    for dx, dy in moves:

        nx = x + dx
        ny = y + dy

        if 0 <= nx < 3 and 0 <= ny < 3:

            temp = [list(row) for row in state]

            temp[x][y], temp[nx][ny] = temp[nx][ny], temp[x][y]

            result.append(tuple(tuple(row) for row in temp))

    return result


def print_board(state):

    for row in state:
        print(*row)


def print_path(parent, end, g_cost):

    path = []

    while end is not None:
        path.append(end)
        end = parent[end]

    path.reverse()
    print("           SOLUTION FOR 8 TILE PUZZLE")
    print("             A* SEARCH ALGORITHM")
    
    print("Heuristic Used : Manhattan Distance")
    print("Evaluation Function : f(n) = g(n) + h(n)")
    print("Where")
    print("g(n) = Path Cost")
    print("h(n) = Manhattan Distance")
    

    for i, state in enumerate(path):

        if i == 0:
            print(" Initial State ")

        elif i == len(path)-1:
            print("Goal State ")

        else:
            print(f"Intermediate State {i} ")

        print_board(state)

        g = g_cost[state]
        h = heuristic(state)
        f = g + h

        print("\nPath Cost (g) =", g)
        print("Manhattan Distance (h) =", h)
        print("Evaluation Function (f = g + h) =", f)

        


# A* Search


def astar():

    pq = []

    heapq.heappush(
        pq,
        (heuristic(initial), 0, initial)
    )

    parent = {initial: None}

    g_cost = {initial: 0}

    visited = set()

    expanded = 0

    while pq:

        f, g, state = heapq.heappop(pq)

        if state == goal:

            print_path(parent, state, g_cost)

            print("Goal Reached Successfully!\n")
            print("\nSummary")
           
            print("Initial State :", initial)
            print("Goal State    :", goal)
            print("Total Moves   :", g)
            print("Path Cost     :", g)
            print("Nodes Expanded:", expanded)
            print("Heuristic Used: Manhattan Distance")

            return

        if state in visited:
            continue

        visited.add(state)

        expanded += 1

        for nxt in neighbors(state):

            new_g = g + 1

            if nxt not in g_cost or new_g < g_cost[nxt]:

                g_cost[nxt] = new_g

                parent[nxt] = state

                new_h = heuristic(nxt)

                new_f = new_g + new_h

                heapq.heappush(
                    pq,
                    (new_f, new_g, nxt)
                )

    print("No Solution Found.")



astar()