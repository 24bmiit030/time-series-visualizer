import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Import data
df = pd.read_csv(
    "fcc-forum-pageviews.csv",
    parse_dates=["date"],
    index_col="date"
)

# 2. Clean data (remove top and bottom 2.5%)
lower = df["value"].quantile(0.025)
upper = df["value"].quantile(0.975)
df = df[(df["value"] >= lower) & (df["value"] <= upper)]


# ------------------------------------------
# Draw Line Plot
# ------------------------------------------
def draw_line_plot():
    df_line = df.copy()

    fig, ax = plt.subplots(figsize=(12, 6))
    ax.plot(df_line.index, df_line["value"], color="red")

    ax.set_title("Daily freeCodeCamp Forum Page Views 5/2016-12/2019")
    ax.set_xlabel("Date")
    ax.set_ylabel("Page Views")

    fig.tight_layout()
    fig.savefig("line_plot.png")
    return fig


# ------------------------------------------
# Draw Bar Plot
# ------------------------------------------
def draw_bar_plot():
    df_bar = df.copy()

    # Add year and month columns
    df_bar["year"] = df_bar.index.year
    df_bar["month"] = df_bar.index.month
    df_bar["month_name"] = df_bar.index.strftime("%b")

    # Group by year and month and calculate mean
    df_grouped = (
        df_bar
        .groupby(["year", "month", "month_name"])["value"]
        .mean()
        .reset_index()
    )

    # Sort months correctly
    df_grouped = df_grouped.sort_values(["year", "month"])

    # Pivot table
    df_pivot = df_grouped.pivot(index="year", columns="month_name", values="value")

    # Ensure month order Jan–Dec
    month_order = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
                   "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    df_pivot = df_pivot[month_order]

    # Plot
    fig = df_pivot.plot(kind="bar", figsize=(12, 8)).figure

    plt.xlabel("Years")
    plt.ylabel("Average Page Views")
    plt.legend(title="Months")

    fig.tight_layout()
    fig.savefig("bar_plot.png")
    return fig


# ------------------------------------------
# Draw Box Plot
# ------------------------------------------
def draw_box_plot():
    df_box = df.copy()
    df_box.reset_index(inplace=True)

    df_box["year"] = df_box["date"].dt.year
    df_box["month"] = df_box["date"].dt.strftime("%b")
    df_box["month_num"] = df_box["date"].dt.month

    # Sort months correctly
    df_box = df_box.sort_values("month_num")

    fig, axes = plt.subplots(1, 2, figsize=(20, 6))

    # Year-wise box plot (Trend)
    sns.boxplot(
        x="year",
        y="value",
        data=df_box,
        ax=axes[0]
    )
    axes[0].set_title("Year-wise Box Plot (Trend)")
    axes[0].set_xlabel("Year")
    axes[0].set_ylabel("Page Views")

    # Month-wise box plot (Seasonality)
    sns.boxplot(
        x="month",
        y="value",
        data=df_box,
        order=["Jan", "Feb", "Mar", "Apr", "May", "Jun",
               "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
        ax=axes[1]
    )
    axes[1].set_title("Month-wise Box Plot (Seasonality)")
    axes[1].set_xlabel("Month")
    axes[1].set_ylabel("Page Views")

    fig.tight_layout()
    fig.savefig("box_plot.png")
    return fig