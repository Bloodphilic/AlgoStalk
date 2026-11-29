from pathlib import Path

import matplotlib.pyplot as plt
from IPython.display import display


PLOTS_DIR = Path(__file__).resolve().parent / "plots"


def save_plot(fig, filename):
    PLOTS_DIR.mkdir(parents=True, exist_ok=True)
    path = PLOTS_DIR / filename
    fig.savefig(path, dpi=180, bbox_inches="tight", facecolor="white")
    print(path)
    return path


def display_equation(equation, fontsize=24, figsize=(16, 1.2)):
    """Display a transparent equation image in Jupyter without saving it."""
    fig = plt.figure(figsize=figsize)
    fig.patch.set_alpha(0)
    fig.text(0.5, 0.5, equation, ha="center", va="center", fontsize=fontsize)
    plt.axis("off")
    display(fig)
    plt.close(fig)


def display_colored_equation(parts, fontsize=24, figsize=(16, 1.2)):
    """Display a transparent equation made from colored math-text parts."""
    fig, ax = plt.subplots(figsize=figsize)
    fig.patch.set_alpha(0)
    ax.axis("off")

    x = 0.01
    for equation, color in parts:
        text = ax.text(x, 0.5, equation, transform=ax.transAxes,
                       ha="left", va="center", fontsize=fontsize, color=color)
        fig.canvas.draw()
        width = text.get_window_extent(fig.canvas.get_renderer()).width
        x += width / ax.bbox.width

    display(fig)
    plt.close(fig)


def display_matrix(matrix_text, fontsize=28, figsize=(8, 2.8)):
    """Display a transparent matrix image in Jupyter without saving it."""
    fig = plt.figure(figsize=figsize)
    fig.patch.set_alpha(0)
    fig.text(0.5, 0.5, matrix_text, ha="center", va="center",
             fontsize=fontsize, family="DejaVu Sans Mono")
    plt.axis("off")
    display(fig)
    plt.close(fig)


def display_matrix_product(matrix, vector, row_labels,
                           matrix_label=r"$A_1$", vector_label=r"$e_{DXY}$",
                           result_label=r"$IRF(1)$", fontsize=18, figsize=(19, 4)):
    """Display a matrix times a column vector, with its result, as one image."""
    result = matrix @ vector  # Calculate before rounding the displayed values.
    rows, columns = matrix.shape
    vector_x = columns + 1.5
    result_x = columns + 3.9
    middle_y = (rows - 1) / 2

    fig, ax = plt.subplots(figsize=figsize)
    fig.patch.set_alpha(0)
    ax.axis("off")
    ax.set_xlim(-1, columns + 6.2)
    ax.set_ylim(-0.8, rows + 0.8)

    def brackets(left, right):
        top, bottom = rows - 0.45, -0.55
        ax.plot([left + 0.12, left, left, left + 0.12],
                [top, top, bottom, bottom], color="black", linewidth=1.5)
        ax.plot([right - 0.12, right, right, right - 0.12],
                [top, top, bottom, bottom], color="black", linewidth=1.5)

    brackets(-0.6, columns - 0.4)
    brackets(vector_x - 0.6, vector_x + 0.6)
    brackets(result_x - 0.6, result_x + 0.6)

    for i in range(rows):
        y = rows - 1 - i
        entries = list(enumerate(matrix[i])) + [(vector_x, vector[i]), (result_x, result[i])]
        for x, value in entries:
            number = f"{value:.3f}"
            if number == "-0.000":
                number = "0.000"
            ax.text(x, y, number, ha="center", va="center",
                    fontsize=fontsize, family="DejaVu Sans Mono")
        ax.text(result_x + 0.9, y, row_labels[i], va="center", fontsize=fontsize)

    for x, symbol in [(columns + 0.3, "×"), (columns + 2.7, "=")]:
        ax.text(x, middle_y, symbol, ha="center", va="center", fontsize=fontsize + 6)
    for x, label in [((columns - 1) / 2, matrix_label),
                     (vector_x, vector_label), (result_x, result_label)]:
        ax.text(x, rows + 0.1, label, ha="center", va="center", fontsize=fontsize + 3)

    fig.tight_layout()
    display(fig)
    plt.close(fig)


def display_colored_matrix(lines, red_lines=(), fontsize=18, figsize=(18, 3.2)):
    """Display a multiline matrix image with selected rows in red."""
    fig = plt.figure(figsize=figsize)
    fig.patch.set_alpha(0)
    top = 0.9
    step = 0.8 / max(len(lines), 1)
    for index, line in enumerate(lines):
        fig.text(
            0.5,
            top - index * step,
            line,
            ha="center",
            va="center",
            fontsize=fontsize,
            family="DejaVu Sans Mono",
            color="red" if index in red_lines else "black",
        )
    plt.axis("off")
    display(fig)
    plt.close(fig)


def display_table(df, fontsize=14, figsize=(10, 2.2)):
    """Display a clean table image in Jupyter without saving it."""
    fig, ax = plt.subplots(figsize=figsize)
    fig.patch.set_alpha(0)
    ax.axis("off")
    table = ax.table(
        cellText=df.values,
        colLabels=df.columns,
        loc="center",
        cellLoc="center",
        colWidths=[0.9 / len(df.columns)] * len(df.columns),
    )
    table.auto_set_font_size(False)
    table.set_fontsize(fontsize)
    table.scale(1, 1.6)
    for cell in table.get_celld().values():
        cell.set_edgecolor("black")
        cell.set_linewidth(0.6)
    plt.tight_layout()
    display(fig)
    plt.close(fig)


def display_colored_table(df, column_colors, fontsize=12, figsize=(10, 2.2)):
    """Display a table with matching colors for headers and values by column."""
    fig, ax = plt.subplots(figsize=figsize)
    fig.patch.set_alpha(0)
    ax.axis("off")
    table = ax.table(
        cellText=df.values,
        colLabels=df.columns,
        loc="center",
        cellLoc="center",
        colWidths=[0.9 / len(df.columns)] * len(df.columns),
    )
    table.auto_set_font_size(False)
    table.set_fontsize(fontsize)
    table.scale(1, 1.6)
    for (row, col), cell in table.get_celld().items():
        cell.set_edgecolor("black")
        cell.set_linewidth(0.6)
        if col < len(df.columns):
            color = column_colors.get(df.columns[col], "black")
            cell.get_text().set_color(color)
    plt.tight_layout()
    display(fig)
    plt.close(fig)

