def calculate_f_value(schedule, companies_data, total_time,
                      w_gap=0.4, w_fluct=0.3, w_stab=0.3):
    """
    Returns one number between 0 and 100. Higher means a better graph.

    schedule       = {"Tesla": [start, end], ...}
    companies_data = {"Tesla": [fluctuation%, stability%, money], ...}
    total_time     = total years (example: 5)
    """

    # ---------- 1) GAP SCORE ----------
    # IsValid() already makes sure there is no empty period, so we measure
    # a different gap: after a company ends, how long until the next company
    # starts? If the next one starts right when it ends, gap = 0 (money is
    # reinvested straight away). If nobody starts again, the money stays idle
    # until the end of the plan.
    gaps = []
    for name in schedule:
        end = schedule[name][1]
        if end >= total_time:
            continue  # plan is over, no gap to measure

        next_starts = []
        for other in schedule:
            if schedule[other][0] >= end:
                next_starts.append(schedule[other][0])

        if len(next_starts) > 0:
            gap = min(next_starts) - end
        else:
            gap = total_time - end
        gaps.append(gap)

    if len(gaps) == 0:
        gap_score = 1.0
    else:
        avg_gap = sum(gaps) / len(gaps)
        gap_score = 1 - (avg_gap / total_time)   # smaller gap = closer to 1

    # ---------- 2) FLUCTUATION SCORE ----------
    # Higher fluctuation should start earlier.
    # earliness is 1 at time 0 and 0 at the end of the plan.
    total_fluct = 0
    fluct_sum = 0
    for name in schedule:
        fluctuation = companies_data[name][0]
        start = schedule[name][0]
        earliness = 1 - (start / total_time)
        fluct_sum += fluctuation * earliness
        total_fluct += fluctuation

    if total_fluct == 0:
        fluct_score = 0.0
    else:
        fluct_score = fluct_sum / total_fluct

    # ---------- 3) STABILITY SCORE ----------
    # Higher stability should get a longer duration.
    total_stab = 0
    stab_sum = 0
    for name in schedule:
        stability = companies_data[name][1]
        duration = schedule[name][1] - schedule[name][0]
        stab_sum += stability * (duration / total_time)
        total_stab += stability

    if total_stab == 0:
        stab_score = 0.0
    else:
        stab_score = stab_sum / total_stab

    # ---------- COMBINE ----------
    f_value = 100 * (w_gap * gap_score + w_fluct * fluct_score + w_stab * stab_score)
    return f_value


# quick test
if __name__ == "__main__":
    data = {
        "Tesla": [13, 70, 20],
        "Microsoft": [10, 80, 29],
        "Nvdia": [3, 95, 10],
        "Facebook": [4, 80, 10],
        "Apple": [8, 30, 10],
        "Google": [9, 94, 21],
    }
    sched = {
        "Tesla": [0, 2],
        "Microsoft": [0, 2.5],
        "Nvdia": [2.5, 4],
        "Facebook": [2, 3.5],
        "Apple": [4, 4.5],
        "Google": [3.5, 5],
    }
    print(calculate_f_value(sched, data, 5))