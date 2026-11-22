### Author: Amit Klein; Date: 07/29/2025; email: a3klein@ucsd.edu

# This file contains code for generating the QC plots for the aggregated experiments. 
import numpy as np

import matplotlib as mpl
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.patches import Rectangle
mpl.style.use('default')
mpl.rcParams['pdf.fonttype'] = 42
mpl.rcParams['ps.fonttype'] = 42
mpl.rcParams['font.family'] = 'sans-serif'
mpl.rcParams['font.sans-serif'] = 'Arial'
mpl.rcParams['figure.dpi'] = 80
mpl.rcParams['savefig.dpi']=300
donor_palette = {'UWA7648': '#D87C79','UCI4723': '#7A4300','UCI2424': '#D7A800','UCI5224': '#AB4CAA'}



# def plot_qc_dataset(): 
def _plot_violin_QC(adata, metric, title:str|None=None, cutoffs_dict = None, top_cut_name:str=None, bottom_cut_name:str=None): 
    """Plots a violin plot for a given metric in the adata object."""
    plot_cutoffs = True if cutoffs_dict is not None else False

    plots = adata.obs[['experiment', 'donor', 'replicate']].drop_duplicates().sort_values(by=['experiment', 'donor']).values
    n_plots = len(plots)
    toplot = adata.obs
    order = plots[:, 0] + "_" + plots[:, 1] + "_" + plots[:, 2]
    toplot['indexer'] = toplot['experiment'].astype(str) + "_" + toplot['donor'].astype(str) + "_" + toplot['replicate'].astype(str)
    toplot['indexer'] = toplot['indexer'].astype('category')

    fig, ax = plt.subplots(figsize=(30, 5), nrows = 1, ncols = 1)

    sns.violinplot(data = toplot, x='indexer', y=metric, order=order, hue="donor",
                   ax=ax, linewidth=0, palette=donor_palette
    )
    ax.set_xlabel("")
    ax.set_ylabel(metric)

    xticks = ax.get_xticks()
    ticks = []
    tick_labels = []
    pre_exp = plots[0, 0]
    pre_tick = xticks[0]
    for tick_mark, (_exp, _donor, _replicates) in zip(xticks, plots): 
        if plot_cutoffs: 
            cutoffs = cutoffs_dict[f"{_exp}_{_donor}_tables"]['cutoffs']
            top_boundary = cutoffs[top_cut_name]
            bottom_boundary = cutoffs[bottom_cut_name]
            xmin = (tick_mark) / len(xticks)
            xmax = (tick_mark + 1) / len(xticks)
            ax.axhline(top_boundary, xmin=xmin, xmax=xmax, color='red', linestyle='--', linewidth=2)
            ax.axhline(bottom_boundary, xmin=xmin, xmax=xmax, color='red', linestyle='--', linewidth=2)
        if (pre_exp != _exp): 
            ax.axvline(tick_mark - 0.5, color='black', linestyle='--', linewidth=2)
            ticks.append( (pre_tick + tick_mark - 1) / 2 )
            tick_labels.append(pre_exp)
            pre_exp = _exp
            pre_tick = tick_mark

    ticks.append( (pre_tick + tick_mark) / 2 )
    tick_labels.append(pre_exp)
    ax.set_xticks(ticks)
    ax.set_xticklabels(tick_labels)

    ax.legend(title="Donor", bbox_to_anchor=(1, 1), loc='upper left', fontsize=12)

    if title is not None: 
        ax.set_title(title, fontsize=20)

    plt.show()

def plot_violin_QC(
        adata, qc_metric:str|list[str],
        title:str|list[str],
        cutoffs_dict=None,
        top_cut_names:str|list[str]=None,
        bottom_cut_names:str|list[str]=None
    ):
    
    """Plots a violin plot for a given QC metric."""
    if isinstance(qc_metric, str):
        qc_metric = [qc_metric]

    if isinstance(title, str):
        title = [title] * len(qc_metric)

    for _metric, _title, _top_cut_name, _bottom_cut_name in zip(qc_metric, title, top_cut_names, bottom_cut_names):
        _plot_violin_QC(adata, _metric, _title, cutoffs_dict, _top_cut_name, _bottom_cut_name)



# + stacked
# TODO: Make a stacked violin plot version for the case where we have the replicate data! 
def _plot_violin_QC(
    adata,
    metric,
    l1="brain_region",
    l2="donor",
    l3="replicate", 
    l1_palette:dict=None,
    l2_palette:dict=None,
    l3_palette:dict=None,
    title:str|None=None,
    cutoffs_dict = None,
    top_cut_name:str=None,
    bottom_cut_name:str=None,
    figsize=(35, 5),
    show:bool=True,
    save_fig:bool=False,
    out_path:str=None,
    tick_label_rename_dict:dict=None,
    def_fontsize:int=14,
    legend_fontsize:int=12,
    title_fontsize:int=20,
    rasterize:bool=False
): 
    """Plots a violin plot for a given metric in the adata object."""
    if l2_palette is None:
        l2_palette = adata.uns[f'{l2}_palette']
    if l3_palette is None:
        l3_palette = adata.uns[f'{l3}_palette']

    plot_cutoffs = True if cutoffs_dict is not None else False
    if plot_cutoffs: 
        if len(cutoffs_dict) > 2: 
            raise ValueError("Cutoffs dict should only have 1-2 keys for the replicates.")
        split = len(cutoffs_dict) == 2
    if l1_palette is None and split == False: 
        l1_palette = adata.uns[f'{l1}_palette']


    plots = adata.obs[[l1, l2, l3]].drop_duplicates().sort_values(by=[l1, l2, l3]).values
    n_plots = len(plots)
    toplot = adata.obs
    order = plots[:, 0] + "_" + plots[:, 1] + "_" + plots[:, 2]
    toplot['indexer'] = toplot[l1].astype(str) + "_" + toplot[l2].astype(str) + "_" + toplot[l3].astype(str)
    toplot['indexer'] = toplot['indexer'].astype('category')

    
    
    y_min, y_max = (np.min(toplot[metric]), np.percentile(toplot[metric], 99.99))
    rect_height = (y_max - y_min) *  0.05
    recy_y_pos = y_max - rect_height

    fig, ax = plt.subplots(figsize=figsize, nrows = 1, ncols = 1)

    if split: 
        sns.violinplot(data = toplot, x='indexer', y=metric, order=order, hue=l3,
                    ax=ax, linewidth=0, palette=l3_palette, split=split, gap=0, width=1, cut=10,
                    rasterized=rasterize
        )
    else:
        sns.violinplot(data = toplot, x='indexer', y=metric, order=order, hue=l1,
                    ax=ax, linewidth=0, palette=l1_palette, split=split, gap=0, width=1, cut=10,
                    rasterized=rasterize
        ) 


    ax.set_xlabel("")
    ax.set_ylabel(metric, fontsize=def_fontsize)

    xticks = ax.get_xticks()
    ticks = []
    tick_labels = []
    pre_exp = plots[0, 0]
    pre_tick = xticks[0]
    l2_handles, l2_labels = [], []
    for tick_mark, (_exp, _donor, _replicates) in zip(xticks, plots): 
        if plot_cutoffs: 
            cutoffs = cutoffs_dict[_replicates][f"{_exp}_{_donor}_tables"]['cutoffs']
            top_boundary = cutoffs[top_cut_name]
            bottom_boundary = cutoffs[bottom_cut_name]
            xmin = (tick_mark) / len(xticks)
            xmax = (tick_mark + 1) / len(xticks)
            ax.axhline(top_boundary, xmin=xmin, xmax=xmax, color='red', linestyle='--', linewidth=2, rasterized=rasterize)
            ax.axhline(bottom_boundary, xmin=xmin, xmax=xmax, color='red', linestyle='--', linewidth=2, rasterized=rasterize)

            # plot donor rectangles
            rect_width = 1.0
            rect_x = tick_mark - rect_width / 2
            rect_color = l2_palette[_donor]
            rect = Rectangle((rect_x, recy_y_pos), rect_width, rect_height,
                            linewidth=0, facecolor=rect_color, alpha=0.8,
                            rasterized=rasterize)
            # handle the donor legend
            rect_legend = ax.add_patch(rect)
            if _donor not in l2_labels:
                l2_handles.append(rect_legend)
                l2_labels.append(_donor)
        if (pre_exp != _exp): 
            ax.axvline(tick_mark - 0.5, color='black', linestyle='--', linewidth=2, rasterized=rasterize)
            ticks.append( (pre_tick + tick_mark - 1) / 2 )
            tick_labels.append(pre_exp)
            pre_exp = _exp
            pre_tick = tick_mark

    ticks.append( (pre_tick + tick_mark) / 2 )
    tick_labels.append(pre_exp)
    ax.set_xticks(ticks)
    tick_labels = [tick_label_rename_dict.get(tl, tl) if tick_label_rename_dict is not None else tl for tl in tick_labels]
    ax.set_xticklabels(tick_labels, fontsize=def_fontsize)
    y_adj = (y_max-y_min) * 0.01
    ax.set_ylim(y_min-y_adj, y_max+y_adj)
    ax.set_yticks(np.arange(int(y_min), int(y_max)+1, step=max(1, int((y_max - y_min) / 4))))
    ax.set_yticklabels([int(i) for i in ax.get_yticks().tolist()], fontsize=def_fontsize)

    l2_legend = ax.legend(
        handles=l2_handles, labels=l2_labels, title="Donor", bbox_to_anchor=(0.996, 1), loc='upper left',
        fontsize=legend_fontsize, title_fontsize=legend_fontsize, frameon=False,
    )
    ax.add_artist(l2_legend)  # Add the legend to the plot
    ax.legend(
        title="Lab", bbox_to_anchor=(1.008, 0.6), loc='upper left',
        fontsize=legend_fontsize, title_fontsize=legend_fontsize, frameon=False
    )

    plt.tight_layout()
    plt.subplots_adjust(right=0.9)  # Adjust right margin to fit legend

    if title is not None: 
        ax.set_title(title, fontsize=title_fontsize)

    if save_fig and out_path is not None:
        plt.savefig(out_path, bbox_inches='tight')
    if show:
        plt.show()
        plt.close() 
    else: 
        return fig, ax

def plot_violin_QC(
    adata,
    qc_metric:str|list[str],
    title:str|list[str],
    cutoffs_dict=None,
    top_cut_names:str|list[str]=None,
    bottom_cut_names:str|list[str]=None,
    show:bool=True,
    save_fig:bool=False,
    out_path:str=None,
    **kwargs
):
    """Plots a violin plot for a given QC metric."""
    if isinstance(qc_metric, str):
        qc_metric = [qc_metric]

    if isinstance(title, str):
        title = [title] * len(qc_metric)

    for _metric, _title, _top_cut_name, _bottom_cut_name in zip(qc_metric, title, top_cut_names, bottom_cut_names):
        _plot_violin_QC(
            adata,
            metric=_metric,
            title=_title,
            cutoffs_dict=cutoffs_dict,
            top_cut_name=_top_cut_name,
            bottom_cut_name=_bottom_cut_name,
            show=show,
            save_fig=save_fig,
            out_path=out_path,
            **kwargs
        )