import random
def IsValid(schedule, total_time, max_companies_at_once):
    # checking rule 1 and 2 first (time bounds and start < end)
    for comp, times in schedule.items():
        st = times[0]
        et = times[1]
        if st < 0 or et > total_time:
            return False


        if st >= et:
            return False

    # checking rule 3 across every 0.5 year step
    steps = int(total_time * 2)
    for i in range(steps):
        curr_t = i * 0.5
        active = 0

        for comp, times in schedule.items():
            st = times[0]
            et = times[1]

            # < et so ending at 3 doesnt clash with starting at 3
            if st <= curr_t < et:
                active += 1


        # cant have 0 companies (empty gap) or more than allowed limit
        if active < 1 or active > max_companies_at_once:
            return False

    return True


def create_random_graph(companies_data, total_time, max_companies_at_once, max_tries=10000):

    # making list of all 0.5 time slots like 0, 0.5, 1.0 ...
    total_pts = int(total_time * 2) + 1
    slots = [i * 0.5 for i in range(total_pts)]

    tries = 0
    while tries < max_tries:
        temp_sched = {}


        for comp in companies_data:
            # pick 2 random slots and sort so start is always smaller
            picked = sorted(random.sample(slots, 2))
            temp_sched[comp] = picked

        if IsValid(temp_sched, total_time, max_companies_at_once):
            return temp_sched


        tries += 1

    # return none if we hit try limit so loop doesnt hang forever
    return None



# quick check with the sample data from main.py
if __name__ == "__main__":
    companies = {
        "Tesla": [13, 70, 20],
        "Microsoft": [10, 80, 29],
        "Nvdia": [3, 95, 10],
        "Facebook": [4, 80, 10],
        "Apple": [8, 30, 10],
        "Google": [9, 94, 21]
    }


    sample_sched = {
        "Tesla": [0, 2],
        "Microsoft": [0, 1.5],
        "Nvdia": [1.5, 3.5],
        "Facebook": [2, 4],
        "Apple": [3.5, 5],
        "Google": [4, 5]
    }

    print("valid check:", IsValid(sample_sched, 5, 2))

    print("random graph:", create_random_graph(companies, 5, 2))
