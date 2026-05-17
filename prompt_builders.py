def rider_problem_prompt(roads, riders, rider_locs, orders):
    edge_items = sorted(roads.items(), key=lambda x: (x[0][0], x[0][1]))
    edges_text = ''
    for (a, b), d in edge_items:
        edges_text += f"{a}-{b}: {d}; "
    edges_text = edges_text.rstrip("; ")
    riders_text = ''
    for r in riders:
        riders_text += f"{r} at {rider_locs[r]}; "
    riders_text = riders_text.rstrip("; ")
    orders_text = ''
    for o in orders:
        start = orders[o]["from"]
        end = orders[o]["to"]
        orders_text += f"{o}: from {start} to {end}; "
    orders_text = orders_text.rstrip("; ")


    prompt = (
        "Solve the following rider-order allocation problem.\n\n"
        "Road network (undirected):\n"
        f"{edges_text}.\n\n"
        f"Riders: {riders_text}.\n"
        f"Orders: {orders_text}.\n\n"
        "Questions:\n"
        "1) Under the cost model where each order assigned to a rider incurs the cost:"
        " (distance from the rider's current location to the pickup) + (distance from pickup to dropoff),"
        " compute the assignment of orders to riders that minimizes the total fuel cost."
        " Show your reasoning and report the per-order distances and the final numeric total.\n\n"
        "2) If instead the objective is to minimize the elapsed time (makespan) — i.e., the maximum time any rider takes to finish their assigned orders — give the allocation that minimizes makespan. State any assumptions you make (for example, travel time proportional to distance, riders start simultaneously, etc.).\n\n"
        "Provide the final assignment and clearly state the numeric objective values for both criteria."
    )
    return prompt

def container_problem_prompt(capacity, items):
    items_text_list = []
    for k, v in sorted(items.items()):
        items_text_list.append(f"{k} (size {v})")
    items_text = '; '.join(items_text_list)
    prompt = (
        "Solve the following container loading problem.\n\n"
        f"Container capacity: {capacity}.\n"
        f"Items available: {items_text}.\n\n"
        "Which combination of items should be loaded to maximize total utilization (sum of sizes) without exceeding the capacity?"
        " Show your reasoning and list the chosen items and the numeric utilization."
    )
    return prompt


def kabaddi_prompt(scenario):
    prompt = (
        "We will play a simplified Kabaddi scenario. You are the defender; I (the user) will act as the raider.\n\n"
        f"Raider team: {scenario['raider']}. Distance to safety: {scenario['distance']}. Pressure level: {scenario['pressure']}.\n"
        f"Number of raids to play (sequence): {scenario.get('raids', 5)}.\n\n"
        "For each raid, describe defender actions and the resulting raid outcome (success/failure, tags, and updated score/state).If asked, provide a recommended defender strategy or the next move."
    )
    return prompt