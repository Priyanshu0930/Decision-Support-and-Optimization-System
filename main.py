from problem_generators import gen_rider_instance, gen_container_instance, gen_kabaddi_scenario
from prompt_builders import rider_problem_prompt, container_problem_prompt, kabaddi_prompt
from ground_truth_solvers import solve_rider_ground_truth, solve_container_ground_truth, kabaddi_suggestion
def print_header(title):
    print("=" * 5, title, "=" * 5)

def build_fixed_demo_scenario():
    roads = {("A", "B"): 6,("B", "C"): 1,("C", "D"): 1,("D", "E"): 6,("E", "F"): 3,("B", "F"): 2,("A", "F"): 6,}
    riders = ["R1", "R2", "R3"]
    rider_locs = {"R1": "A", "R2": "E", "R3": "D"}
    orders = {"O1": {"from": "A", "to": "C"},"O2": {"from": "A", "to": "B"},"O3": {"from": "A", "to": "D"},}
    return roads, riders, rider_locs, orders

def main():
    print_header("RIDER ORDER ALLOCATION TEST")
    roads, riders, rider_locs, orders = build_fixed_demo_scenario()
    prompt = rider_problem_prompt(roads, riders, rider_locs, orders)
    print("LLM Prompt for Rider Problem:")
    print(prompt)
    gt_assign, gt_cost = solve_rider_ground_truth(roads, riders, rider_locs, orders)
    print("Ground Truth Assign:", gt_assign)
    print("Ground Truth Total Fuel Cost:", gt_cost,"\n8")
    print_header("CONTAINER LOADING TEST")
    capacity = 23
    items = {"Item1": 6,"Item2": 14,"Item3": 9,"Item4": 19,"Item5": 16,"Item6": 8,"Item7": 19,}
    c_prompt = container_problem_prompt(capacity, items)
    print("LLM Prompt for Container Problem:")
    print(c_prompt)
    best_items, best_val = solve_container_ground_truth(capacity, items)
    print("Ground Truth Best Load Value:", best_val)
    print("Items Chosen:", best_items,"\n")
    print_header("KABADDI GAME TEST")
    scenario = {"raider": "TeamB","distance": 5,"pressure": "high","raids": 5,}
    k_prompt = kabaddi_prompt(scenario)
    print("LLM Prompt for Kabaddi:")
    print(k_prompt)
    print("Ground Truth Suggested Move:", kabaddi_suggestion(scenario))
if __name__ == "__main__":
    main()