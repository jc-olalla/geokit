from typing import List, Optional, Tuple, Union

import matplotlib.pyplot as plt


def make_canvas(
    size_x: Optional[float] = None,
    size_y: Optional[float] = None,
    *bboxes: Tuple[float, float, float, float],
    projections: Optional[List[Union[str, None]]] = None,
    fig: Optional[plt.Figure] = None,
) -> Tuple[plt.Figure, Union[plt.Axes, List[plt.Axes]]]:
    """
    Create a matplotlib figure with multiple axes based on given bounding boxes and optional projections.
    Dimensions are defined in centimeters unless an existing figure is provided.

    Parameters
    ----------
    size_x : float, optional
        Width of the figure in centimeters. Ignored if `fig` is provided.
    size_y : float, optional
        Height of the figure in centimeters. Ignored if `fig` is provided.
    bboxes : tuple of floats
        Bounding boxes for the axes in format (x_ini, y_ini, width, height) where
        (x_ini, y_ini) is the lower-left corner of the bounding box and
        (width, height) are its dimensions. All units are in centimeters.
    projections : list of str or None, optional
        List of projections for each axis. If not provided, no projections are applied.
    fig : matplotlib.figure.Figure, optional
        An existing figure to which axes will be added. If not provided, a new figure is created.

    Returns
    -------
    matplotlib.figure.Figure
        The matplotlib figure object containing the axes.
    matplotlib.axes.Axes or list of matplotlib.axes.Axes
        The added axes. A single bounding box returns an Axes directly.
        Zero or multiple bounding boxes return a list.

    Raises
    ------
    ValueError
        If the number of projections does not match the number of bounding boxes.
    ValueError
        If `size_x` and `size_y` are not provided and `fig` is not provided.
    """
    if fig is None:
        if size_x is None or size_y is None:
            raise ValueError(
                "If no figure is provided, both size_x and size_y must be specified."
            )
        fig = plt.figure(figsize=(size_x / 2.54, size_y / 2.54))
    else:
        size_x, size_y = fig.get_size_inches() * 2.54  # Convert inches to centimeters

    if projections is None:
        projections = [None] * len(bboxes)

    if len(projections) != len(bboxes):
        raise ValueError(
            "Number of projections must match the number of bounding boxes."
        )

    axes_list = []
    for bbox, projection in zip(bboxes, projections):
        x_frac = bbox[0] / size_x
        y_frac = bbox[1] / size_y
        width_frac = bbox[2] / size_x
        height_frac = bbox[3] / size_y

        ax = fig.add_axes(
            [x_frac, y_frac, width_frac, height_frac], projection=projection
        )
        ax.set_position([x_frac, y_frac, width_frac, height_frac])  # force size
        axes_list.append(ax)

    if len(axes_list) == 1:
        return fig, axes_list[0]
    return fig, axes_list
