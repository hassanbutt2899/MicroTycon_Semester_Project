import matplotlib.pyplot as plt
import numpy as np


def draw_graph(schedule, companies_data, total_time,
               start_year=2027,
               output_file="final_graph.png"):
    """
    schedule = {
        "Tesla": [1.0, 2.5],
        "Apple": [2.5, 4.0]
    }

    companies_data = {
        "Tesla": [fluctuation, stability, money],
        "Apple": [fluctuation, stability, money]
    }
    """

    companies = list(schedule.keys())
    n = len(companies)

    # 15 different colors
    colors = [
        "#e41a1c", "#377eb8", "#4daf4a", "#984ea3", "#ff7f00",
        "#ffff33", "#a65628", "#f781bf", "#999999", "#66c2a5",
        "#fc8d62", "#8da0cb", "#e78ac3", "#a6d854", "#ffd92f"
    ]

    # Bigger height if more companies
    fig_height = max(8, n * 0.75)
    fig, ax = plt.subplots(figsize=(16, fig_height))

    y_positions = np.arange(n)  

    for i, company in enumerate(companies):
        start = schedule[company][0]
        end = schedule[company][1]
        duration = end - start

        # Convert to calendar years
        graph_start = start_year + start

        color = colors[i % 15]

        ax.barh(
            y_positions[i],
            duration,
            left=graph_start,
            height=0.8,
            color=color,
            edgecolor="black"
        )

        # Money label
        money = companies_data[company][2]
        ax.text(
            graph_start + duration / 2,
            y_positions[i],
            f"{money:.2f}M$",
            ha="center",
            va="center",
            color="white",
            fontsize=11,
            fontweight="bold"
        )

    # Company names
    ax.set_yticks(y_positions)
    ax.set_yticklabels(companies, fontsize=12)
    ax.invert_yaxis()

    # Clear year labels
    major_ticks = np.arange(start_year, start_year + total_time + 1, 1)
    minor_ticks = np.arange(start_year, start_year + total_time + 0.5, 0.5)

    ax.set_xticks(major_ticks)
    ax.set_xticks(minor_ticks, minor=True)

    ax.set_xticklabels([str(int(year)) for year in major_ticks], fontsize=12)

    # Grid lines
    ax.grid(axis="x", which="major", linestyle="--", alpha=0.6)
    ax.grid(axis="x", which="minor", linestyle=":", alpha=0.3)

    ax.set_axisbelow(True)

    ax.set_xlim(start_year, start_year + total_time)

    ax.set_title("MicroTycoon Investment Schedule",
                 fontsize=22, fontweight="bold")
    ax.set_xlabel("Calendar Years", fontsize=14)

    plt.tight_layout()
    plt.savefig(output_file, dpi=300)
    plt.close()