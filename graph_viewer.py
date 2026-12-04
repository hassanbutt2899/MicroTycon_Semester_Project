import matplotlib.pyplot as plt

def show_final_graph(schedule, companies_data, plan_start_year, total_time):

    companies = list(schedule.keys())
    fig, ax = plt.subplots(figsize=(12, max(4, len(companies) * 0.8)))
    for i, company in enumerate(companies):
        start, end = schedule[company]
        money = companies_data[company][2]
        color = plt.cm.tab20(i % 20)
        ax.barh(
            i,
            end - start,
            left=start,
            height=0.55,
            color=color,
            edgecolor="black",
            linewidth=0.5
        )
        ax.text(
            start + (end - start) / 2,
            i,
            f"{money}M$",
            ha="center",
            va="center",
            color="white",
            fontweight="bold"
        )

    ax.set_yticks(range(len(companies)))
    ax.set_yticklabels(companies)

    ticks = []
    for i in range(int(total_time * 2) + 1):
       ticks.append(i / 2)
    tick_labels = []
    for t in ticks:
        year = plan_start_year + int(t)
        if t % 1 == 0:
            tick_labels.append(str(year))
        else:
            tick_labels.append(f"{year}.5")

    ax.set_xticks(ticks)
    ax.set_xticklabels(tick_labels)

    ax.set_xlim(0, total_time)
    ax.set_xlabel("Calendar Years")
    ax.set_title("MicroTycoon Investment Schedule", fontsize=15, fontweight="bold")

    ax.grid(axis="x", linestyle="--", alpha=0.4)
    ax.set_axisbelow(True)

    ax.invert_yaxis()

    plt.tight_layout()
    plt.show()
