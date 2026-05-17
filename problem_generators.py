import random
def gen_rider_instance(num_locations=6, num_riders=3, num_orders=3, seed=None):
    if seed is not None:
        random.seed(seed)
    nodes = []
    for i in range(num_locations):
        letter = chr(ord('A') + i)
        nodes.append(letter)
    roads = {}
    for i in range(1, num_locations):
        a = nodes[i - 1]
        b = nodes[i]
        d = random.randint(1, 6)
        key = tuple(sorted((a, b)))
        roads[key] = d
    extra = max(0, num_locations // 2)
    for _ in range(extra):
        a, b = random.sample(nodes, 2)
        key = tuple(sorted((a, b)))
        if key not in roads:
            roads[key] = random.randint(1, 7)
    riders = []
    for i in range(1, num_riders + 1):
        riders.append(f"R{i}")
    rider_locs = {}
    for r in riders:
        rider_locs[r] = random.choice(nodes)
    orders = {}
    possible_pairs = []
    for a in nodes:
        for b in nodes:
            if a != b:
                possible_pairs.append((a, b))
    for i in range(1, num_orders + 1):
        s, t = random.choice(possible_pairs)
        orders[f'O{i}'] = {'from': s, 'to': t}
    return roads, riders, rider_locs, orders

def gen_container_instance(num_items=7, min_size=5, max_size=20, capacity=None, seed=None):
    if seed is not None:
        random.seed(seed)
    items = {}
    for i in range(1, num_items + 1):
        items[f'Item{i}'] = random.randint(min_size, max_size)
    if capacity is None:
        capacity = sum(sorted(items.values())[: max(2, num_items // 2)])
    return capacity, items


def gen_kabaddi_scenario(raids=5, seed=None):
    if seed is not None:
        random.seed(seed)
    raider = random.choice(['TeamA', 'TeamB'])
    distance = random.randint(1, 6)
    pressure = random.choice(['low', 'medium', 'high'])
    scenario = {'raider': raider, 'distance': distance, 'pressure': pressure, 'raids': raids}
    return scenario