"""Shared scale bar for BG spatial figures."""
import numpy as np
import matplotlib.patches as mpatches


def _nice_length(target: float) -> float:
    """Round to 1/2/5 x 10^n."""
    order = 10 ** np.floor(np.log10(target))
    m = target / order
    nice = 1 if m < 1.5 else 2 if m < 3.5 else 5 if m < 7.5 else 10
    return nice * order


def make_scale_bar(
    ax,
    x_coords=None,
    y_coords=None,
    microns_per_pixel: float = 1.0,
    length_um: float | None = None,
    x_pct: float = 100,
    color: str = "black",
    bg_color: str | None = "white",
    bg_alpha: float = 0.8,
    linewidth: float = 2,
    fontsize: float | None = None,
):
    """
    Adds a scale bar to the bottom-right of the axes. Handles inverted y-axes (imshow).

    Parameters:
        ax: matplotlib Axes.
        x_coords: x coordinates of the plotted data; sets bar length and right anchor. None = current xlim.
        y_coords: unused; kept for API compatibility.
        microns_per_pixel: µm per data unit (1 for MERFISH µm coordinates).
        length_um: fixed bar length in µm. None = ~1/6 of the x-range, rounded to 1/2/5.
        x_pct: percentile of x_coords anchoring the bar's right end (100 = right side).
        color: bar and label colour.
        bg_color: backing box colour; None = no box.
        fontsize: label size; None = rcParams.
    """
    xlim, ylim = ax.get_xlim(), ax.get_ylim()
    x_coords = np.asarray(xlim if x_coords is None else x_coords, dtype=float)

    if length_um is None:
        x_length_um = (np.nanmax(x_coords) - np.nanmin(x_coords)) * microns_per_pixel
        length_um = _nice_length(x_length_um / 6)
    L = length_um / microns_per_pixel
    label = f"{length_um / 1000:.1f} mm" if length_um >= 1000 else f"{length_um:.0f} µm"

    # bar extends leftward from the anchor
    x_ref = np.nanpercentile(x_coords, x_pct)
    x_end = x_ref - L * 0.1
    x_start = x_ref - L * 1.1

    # 5% above the visual bottom; `up` flips offsets on inverted axes
    up = 1 if ylim[1] > ylim[0] else -1
    y_pos = ylim[0] + (ylim[1] - ylim[0]) * 0.05
    y_bar = y_pos + up * L * 0.3

    if bg_color is not None:
        ax.add_patch(mpatches.Rectangle(
            (x_start - L * 0.05, y_pos - up * L * 0.05),
            width=(x_end - x_start) + L * 0.1,
            height=up * L * 0.4,
            color=bg_color, alpha=bg_alpha, zorder=10,
        ))
    ax.plot([x_start, x_end], [y_bar, y_bar], color=color, linewidth=linewidth, zorder=11)
    ax.text((x_start + x_end) / 2, y_bar, label, color=color, ha="center", va="bottom", zorder=12,
            fontsize=fontsize)

    # drawing must not autoscale the panel
    ax.set_xlim(xlim)
    ax.set_ylim(ylim)
