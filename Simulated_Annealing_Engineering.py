"""Hassan: Simulated Annealing mathematics for one starting schedule."""
import math
import random
from copy import deepcopy
from f_value import calculate_f_value
from neighbour import make_neighbour
from validator import IsValid


def simulated_annealing(schedule, companies_data, total_time,
                        max_companies_at_once, initial_temperature=10.0,
                        cooling_rate=0.99, min_temperature=0.01,
                        max_iterations=1000):
    def valid(candidate):
        return IsValid(candidate, total_time, max_companies_at_once)

    if not valid(schedule):
        raise ValueError('Initial schedule is invalid.')
    if not (initial_temperature > min_temperature > 0 and 0 < cooling_rate < 1 and max_iterations > 0):
        raise ValueError('Invalid annealing parameters.')

    current = deepcopy(schedule)
    current_f = calculate_f_value(current, companies_data, total_time)
    best = deepcopy(current)
    best_f = current_f
    temperature = initial_temperature
    iterations = 0
    while temperature > min_temperature and iterations < max_iterations:
        neighbour = make_neighbour(current, valid)
        if neighbour is None:
            break  # No valid single-step move; the handler can restart.
        if valid(neighbour):
            next_f = calculate_f_value(neighbour, companies_data, total_time)
            delta = next_f - current_f
            if delta >= 0 or random.random() < math.exp(delta / temperature):
                current, current_f = neighbour, next_f
                if current_f > best_f:
                    best, best_f = deepcopy(current), current_f
        temperature *= cooling_rate
        iterations += 1
    return best, best_f, iterations
