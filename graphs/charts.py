"""
Factories de graphiques Plotly pour données hospitalières.

Chaque fonction renvoie une ``plotly.graph_objects.Figure`` (sans ``.show()``).
"""

from __future__ import annotations

from typing import Any, Mapping, Optional, Sequence, Union

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# Palettes utilisées dans le notebook d'origine (clés optionnelles)
PALETTES: dict[str, Sequence[str]] = {
    "dense_r": px.colors.sequential.dense_r,
    "emerald_r": px.colors.sequential.Emrld_r,
    "matter_r": px.colors.sequential.matter_r,
    "purples_r": px.colors.sequential.Purples_r,
    "magenta_r": px.colors.sequential.Magenta_r,
    "blues_r": px.colors.sequential.Blues_r,
    "brwnyl_r": px.colors.sequential.Brwnyl_r,
}


def _resolve_palette(
    color_discrete_sequence: Optional[Sequence[str]],
    palette: Optional[str],
) -> Optional[Sequence[str]]:
    if color_discrete_sequence is not None:
        return color_discrete_sequence
    if palette is not None and palette in PALETTES:
        return PALETTES[palette]
    return None


def histogram_numeric(
    df: pd.DataFrame,
    x: str,
    title: str,
    *,
    labels: Optional[Mapping[str, str]] = None,
    yaxis_title: str = "Fréquence",
    bargap: float = 0.1,
) -> go.Figure:
    """Histogramme sur une colonne numérique."""
    fig = px.histogram(df, x=x, title=title, labels=dict(labels or {}))
    fig.update_layout(bargap=bargap, yaxis_title=yaxis_title)
    return fig


def bar_vertical(
    df: pd.DataFrame,
    x: str,
    y: str,
    title: str,
    *,
    labels: Optional[Mapping[str, str]] = None,
    color: Optional[str] = None,
    color_discrete_sequence: Optional[Sequence[str]] = None,
    palette: Optional[str] = None,
    text_auto: Optional[Union[str, bool]] = None,
    yaxis_title: Optional[str] = None,
    xaxis_tickangle: Optional[float] = -25,
    bargap: float = 0.1,
) -> go.Figure:
    """Diagramme en barres verticales (comptages, moyennes, etc.)."""
    seq = _resolve_palette(color_discrete_sequence, palette)
    fig = px.bar(
        df,
        x=x,
        y=y,
        title=title,
        labels=dict(labels or {}),
        color=color,
        color_discrete_sequence=seq,
        text_auto=text_auto,
    )
    layout: dict[str, Any] = {"bargap": bargap}
    if yaxis_title is not None:
        layout["yaxis_title"] = yaxis_title
    if xaxis_tickangle is not None:
        layout["xaxis_tickangle"] = xaxis_tickangle
    fig.update_layout(**layout)
    return fig


def pie_distribution(
    df: pd.DataFrame,
    names: str,
    values: str,
    title: str,
    *,
    labels: Optional[Mapping[str, str]] = None,
    textposition: str = "inside",
    textinfo: str = "percent+label",
) -> go.Figure:
    """Camembert (répartition par catégorie)."""
    fig = px.pie(
        df,
        names=names,
        values=values,
        title=title,
        labels=dict(labels or {}),
    )
    fig.update_traces(textposition=textposition, textinfo=textinfo)
    return fig


def scatter_colored(
    df: pd.DataFrame,
    x: str,
    y: str,
    title: str,
    *,
    color: str,
    labels: Optional[Mapping[str, str]] = None,
    color_continuous_scale: Union[str, Sequence[str]] = px.colors.sequential.Bluered,
    opacity: float = 1.0,
    marker_size: int = 7,
) -> go.Figure:
    """Nuage de points avec dégradé sur ``color`` (colonne numérique)."""
    fig = px.scatter(
        df,
        x=x,
        y=y,
        color=color,
        title=title,
        labels=dict(labels or {}),
        opacity=opacity,
        color_continuous_scale=color_continuous_scale,
    )
    fig.update_traces(marker=dict(size=marker_size))
    return fig


def box_categorical(
    df: pd.DataFrame,
    x: str,
    y: str,
    title: str,
    *,
    labels: Optional[Mapping[str, str]] = None,
    color: Optional[str] = None,
    show_legend: bool = False,
    xaxis_tickangle: float = -20,
) -> go.Figure:
    """Boîtes à moustaches par catégorie sur l'axe x."""
    fig = px.box(
        df,
        x=x,
        y=y,
        title=title,
        labels=dict(labels or {}),
        color=color if color is not None else x,
    )
    fig.update_layout(showlegend=show_legend, xaxis_tickangle=xaxis_tickangle)
    return fig


def bar_horizontal(
    df: pd.DataFrame,
    x: str,
    y: str,
    title: str,
    *,
    labels: Optional[Mapping[str, str]] = None,
    categoryorder: str = "total ascending",
) -> go.Figure:
    """Barres horizontales (ex. importances de variables)."""
    fig = px.bar(
        df,
        x=x,
        y=y,
        orientation="h",
        title=title,
        labels=dict(labels or {}),
    )
    fig.update_layout(yaxis={"categoryorder": categoryorder})
    return fig
