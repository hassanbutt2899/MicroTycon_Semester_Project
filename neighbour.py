import random
from copy import deepcopy

def make_neighbour(schedule, IsValid):
    neighbours = []

    for company in schedule:
        for index in [0, 1]:
            for change in [-0.5, 0.5]:
                new_schedule = deepcopy(schedule)
                new_schedule[company][index] += change

                if IsValid(new_schedule):
                    neighbours.append(new_schedule)

    if len(neighbours) == 0:
        return None

    return random.choice(neighbours)