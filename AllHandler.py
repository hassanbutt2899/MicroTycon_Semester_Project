from Random_Graph_Generator import create_random_graph
from Simulated_Annealing_Engineering import simulated_annealing


class AllHandler:
    def __init__(self, total_time, total_breakout, total_money, companies_data,restarts=5, max_iterations=1000):
        self.total_time = total_time
        self.total_breakout = total_breakout
        self.total_money = total_money
        self.companies_data = companies_data
        self.total_companies = len(companies_data)
        if not 1 <= total_breakout <= self.total_companies:
            raise ValueError('Breakouts must not exceed the company count.')
        self.max_companies_at_once = self.total_companies // total_breakout
        if total_time <= 0 or total_time * 2 != int(total_time * 2):
            raise ValueError('Time must be positive and in half-year steps.')
        if self.total_companies > int(total_time * 2) * self.max_companies_at_once:
            raise ValueError('No valid schedule: increase total time or reduce breakouts.')
        if restarts < 1 or max_iterations < 1:
            raise ValueError('Restart and iteration counts must be positive.')
        self.restarts = restarts
        self.max_iterations = max_iterations

    def run(self):
        best_schedule = None
        best_f = float('-inf')
        for _ in range(self.restarts):
            initial = create_random_graph(self.companies_data, self.total_time,
                                          self.max_companies_at_once)
            if initial is None:
                continue
            schedule, score, _ = simulated_annealing(
                initial, self.companies_data, self.total_time,
                self.max_companies_at_once, max_iterations=self.max_iterations)
            if score > best_f:
                best_schedule, best_f = schedule, score
        if best_schedule is None:
            raise RuntimeError('No valid schedule could be generated.')
        return {'schedule': best_schedule, 'f_value': best_f,
                'max_companies_at_once': self.max_companies_at_once}
