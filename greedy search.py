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

    moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]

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



def print_path(parent, end):

    path = []

    while end is not None:
        path.append(end)
        end = parent[end]

    path.reverse()

 
    print("         GREEDY BEST-FIRST SEARCH")

    print("Heuristic Used : Manhattan Distance")
    print("Evaluation Function : f(n) = h(n)\n")


    for i, state in enumerate(path):

        if i == 0:
            print("  Initial State ")

        elif i == len(path) - 1:
            print("  \nGoal State  ")

        else:
            print(f" \n\nIntermediate State {i} ")

        print()

        print_board(state)

        h = heuristic(state)

        print("\nManhattan Distance (h) =", h)
        print("Evaluation Function (f = h) =", h)

  

    return len(path) - 1


def greedy():

    pq = []

    heapq.heappush(
        pq,
        (heuristic(initial), initial)
    )

    visited = set()

    parent = {initial: None}

    expanded = 0

    while pq:

        h, state = heapq.heappop(pq)

        if state == goal:

            moves = print_path(parent, state)

            print("Goal Reached Successfully!\n")

           
            print("Initial State :", initial)
            print("Goal State    :", goal)
            print("Total Moves   :", moves)
            print("Nodes Expanded:", expanded)
            print("Heuristic Used: Manhattan Distance")
            print("Evaluation Function: f(n) = h(n)")

            return

        if state in visited:
            continue

        visited.add(state)

        expanded += 1

        for nxt in neighbors(state):

            if nxt not in visited:

                if nxt not in parent:
                    parent[nxt] = state

                heapq.heappush(
                    pq,
                    (heuristic(nxt), nxt)
                )

    print("No Solution Found.")



greedy()