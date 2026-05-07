from functools import reduce


def ConquestCampaign(N, M, L, battalion):
    # Разбиваем battalion на пары координат через функциональный подход
    initial_cells = frozenset(
        (battalion[i*2], battalion[i*2 + 1])
        for i in range(L)
    )
    total_cells = N * M
    
    # Вспомогательная: соседи клетки в пределах поля
    def neighbors(x, y):
        return frozenset(filter(
            lambda p: 1 <= p[0] <= N and 1 <= p[1] <= M,
            [(x-1, y), (x+1, y), (x, y-1), (x, y+1)]
        ))
    
    # Вспомогательная: все соседи фронта, ещё не захваченные
    def next_frontier(frontier, captured):
        all_neighbors = reduce(
            lambda acc, cell: acc | neighbors(*cell),
            frontier,
            frozenset()
        )
        return all_neighbors - captured
    
    def simulate(day, frontier, captured):
        new_captured = captured | frontier
        
        if len(new_captured) == total_cells:
            return day
        
        new_frontier = next_frontier(frontier, new_captured)
        return simulate(day + 1, new_frontier, new_captured)
    
    return simulate(1, initial_cells, frozenset())


# Example
N = 3
M = 4
L = 2
battalion=[2, 2, 3, 4]
print(ConquestCampaign(N, M, L, battalion))  # >> 3