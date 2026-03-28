"""
Visualisations Plotly factorisées pour l'analyse hospitalière (notebook data_viz_medical).
"""

from .charts import (
    bar_horizontal,
    bar_vertical,
    box_categorical,
    histogram_numeric,
    pie_distribution,
    scatter_colored,
)

__all__ = [
    "bar_horizontal",
    "bar_vertical",
    "box_categorical",
    "histogram_numeric",
    "pie_distribution",
    "scatter_colored",
]
