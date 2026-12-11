import random


def make_neighbour(schedule, IsValid):
    """Find a random valid neighbour of a valid half-year schedule."""
    if not schedule:
        return None

    companies = list(schedule)
    total_time = max(times[1] for times in schedule.values())
    moves = []

    # Count active companies in each half-year slot only once.
    active = [0] * int(total_time * 2)
    for start, end in schedule.values():
        for slot in range(int(start * 2), int(end * 2)):
            active[slot] += 1

    # 1. Change one start or end by 0.5 years.
    for company in companies:
        start, end = schedule[company]

        # Extend only within the timeline.
        if start >= 0.5:
            moves.append({company: [start - 0.5, end]})
        if end + 0.5 <= total_time:
            moves.append({company: [start, end + 0.5]})

        # Shorten only if another company covers the removed slot.
        if end - start > 0.5:
            if active[int(start * 2)] > 1:
                moves.append({company: [start + 0.5, end]})
            if active[int(end * 2) - 1] > 1:
                moves.append({company: [start, end - 0.5]})

    # 2. Swap the complete investment periods of two companies.
    for i in range(len(companies)):
        for j in range(i + 1, len(companies)):
            a = companies[i]
            b = companies[j]
            if schedule[a] != schedule[b]:
                moves.append({a: schedule[b], b: schedule[a]})

    # 3. Move shared boundaries without creating a gap or overlap.
    for a in companies:
        for b in companies:
            if a != b and schedule[a][1] == schedule[b][0]:
                start_a, boundary = schedule[a]
                _, end_b = schedule[b]

                for change in [-0.5, 0.5]:
                    new_boundary = boundary + change
                    if start_a < new_boundary < end_b:
                        moves.append({a: [start_a, new_boundary],
                                      b: [new_boundary, end_b]})

    # Try moves in random order, checking the full rules only as needed.
    random.shuffle(moves)
    for move in moves:
        # Copy the schedule only when trying a possible move.
        candidate = {name: times.copy() for name, times in schedule.items()}
        for company, times in move.items():
            candidate[company] = times.copy()

        # Final check includes the maximum overlap limit.
        if IsValid(candidate):
            return candidate

    return None
