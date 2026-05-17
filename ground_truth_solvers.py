import itertools
def floyd_warshall(roads):
    node_set = set()
    for a, b in roads.keys():
        node_set.add(a)
        node_set.add(b)
    nodes = sorted(node_set)
    INF = 10**9
    dist = {}
    for u in nodes:
        dist[u] = {}          
        for v in nodes:
            dist[u][v] = INF  
    for u in nodes:
        dist[u][u]=0
    for (a,b),d in roads.items():
        dist[a][b]=min(dist[a][b], d)
        dist[b][a]=min(dist[b][a], d)
    for k in nodes:
        for i in nodes:
            for j in nodes:
                if dist[i][j] > dist[i][k] + dist[k][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]
    return dist

def solve_rider_ground_truth(roads, riders, rider_locs, orders):
    dist = floyd_warshall(roads)
    order_ids = list(orders.keys())
    rider_ids = list(riders)
    best_cost = None
    best_assign = None
    from itertools import product
    for assign_tuple in product(rider_ids, repeat=len(order_ids)):
        assign = dict(zip(order_ids, assign_tuple))
        total = 0
        for oid, rid in assign.items():
            s = orders[oid]['from']
            t = orders[oid]['to']
            start = rider_locs[rid]
            total += dist[start][s] + dist[s][t]
        if best_cost is None or total < best_cost:
            best_cost = total
            best_assign = assign.copy()
    return best_assign, best_cost

def solve_container_ground_truth(capacity, items):
    names = list(items.keys())
    n = len(names)
    best_sum = -1
    best_subset = []
    for mask in range(1 << n):
        total = 0
        subset = []
        for i in range(n):
            if mask & (1 << i):
                total += items[names[i]]
                subset.append(names[i])
        if total <= capacity and total > best_sum:
            best_sum = total
            best_subset = subset[:]
    return best_subset, best_sum


def kabaddi_suggestion(scenario):
    d = scenario.get('distance', 3)
    p = scenario.get('pressure', 'medium')
    if d <= 2 and p in ('low', 'medium'):
        return 'attempt quick tag and return'
    if d <= 2 and p == 'high':
        return 'dash directly to safety'
    if d > 2 and p == 'high':
        return 'avoid risky moves, try feint and retreat'
    return 'probe cautiously and retreat if pressured'