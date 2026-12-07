import matplotlib.pyplot as plt
import numpy as np

try:
    from .functions import *
    from .operations import *
    from .dataset import DataSet
except ImportError:
    from functions import *
    from operations import *
    from dataset import DataSet

plt.rcParams['errorbar.capsize'] = 4


def plotLinReg(dataset):
    plt.figure(figsize=(12,8))
    plt.errorbar(dataset.x, dataset.y, xerr=dataset.ux, yerr=dataset.uy, c="black", fmt="o")

    adjust = dataset.adjust
    x = np.linspace(min(dataset.x), max(dataset.x), 100)
    y = dataset.fit_type(adjust.beta, x)
    plt.plot(x, y, c="orange", label=getPolynomialLabel2(adjust.beta, adjust.sd_beta, dataset.labelx, dataset.labely))

    plt.title(dataset.titulo)
    plt.xlabel(dataset.labelx)
    plt.ylabel(dataset.labely)
    plt.legend(fontsize='12')
    plt.grid()
    plt.show()
    return adjust


def plotQuadReg(dataset):
    plt.figure(figsize=(12,8))
    plt.errorbar(dataset.x, dataset.y, xerr=dataset.ux, yerr=dataset.uy, c="black", fmt="o")

    adjust = dataset.adjust
    x = np.linspace(min(dataset.x), max(dataset.x), 100)
    y = dataset.fit_type(adjust.beta, x)
    plt.plot(x, y, c="orange", label=getPolynomialLabel2(adjust.beta, adjust.sd_beta, dataset.labelx, dataset.labely))

    plt.title(dataset.titulo)
    plt.xlabel(dataset.labelx)
    plt.ylabel(dataset.labely)
    plt.legend(fontsize='12')
    plt.grid()
    plt.show()
    return adjust


def plotFinal(dataset, xres=[], yres=[], xscale='linear', yscale='linear', s=5):
    plt.figure(figsize=(10,6))
    adjust = dataset.adjust
    x1, y1 = dataset.x, dataset.y
    xerr1, yerr1 = dataset.ux, dataset.uy
    title, xlabel, ylabel = dataset.titulo, dataset.labelx, dataset.labely

    if len(xres) == 0:
        x = np.linspace(min(x1), max(x1), 100)
    else:
        x = np.linspace(min(min(x1), min(xres)), max(max(x1), max(xres)), 100)
    
    y = dataset.fit_type(adjust.beta, x)
    plt.plot(x, y, c="orange", label=getPolynomialLabel2(adjust.beta, adjust.sd_beta, xlabel, ylabel), zorder=3)
    plt.errorbar(x1, y1, xerr=xerr1, yerr=yerr1, c="black", fmt="o", label="Pontos Experimentais", zorder=2, markersize=s)

    if len(xres) != 0:
        plt.plot(xres, yres, c="red", marker="o", ls="", label="Pontos Experimentais Rejeitados", zorder=1, markersize=s)

    plt.title(rf"${title}$")
    plt.xlabel(rf"${xlabel}$")
    plt.ylabel(rf"${ylabel}$")
    plt.xscale(xscale)
    plt.yscale(yscale)
    plt.legend()
    plt.grid()
    plt.show()
    return adjust


def plotFinalwResidues(dataset, xres=[], yres=[], adjust1=None, stdy=0, xscale='linear', yscale='linear', s=5, tol=1):
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 6), gridspec_kw={'height_ratios': [3, 1]}, sharex=True)
    adjust = dataset.adjust
    if adjust1 is None:
        adjust1 = adjust

    x1, y1 = dataset.x, dataset.y
    xerr1, yerr1 = dataset.ux, dataset.uy
    title, xlabel, ylabel = dataset.titulo, dataset.labelx, dataset.labely

    if len(xres) == 0:
        x = np.linspace(min(x1), max(x1), 100)
    else:
        x = np.linspace(min(min(x1), min(xres)), max(max(x1), max(xres)), 100)
    
    y = dataset.fit_type(adjust.beta, x)
    ax1.plot(x, y, c="orange", label=getPolynomialLabel2(adjust.beta, adjust.sd_beta, xlabel, ylabel), zorder=3)
    ax1.errorbar(x1, y1, xerr=xerr1, yerr=yerr1, c="black", fmt="o", label="Pontos Experimentais", zorder=2, markersize=s)

    if len(xres) != 0:
        ax1.plot(xres, yres, c="red", marker="o", ls="", label="Pontos Experimentais Rejeitados", zorder=1, markersize=s)

    ax1.set_title(rf"${title}$")
    ax1.set_ylabel(rf"${ylabel}$")
    ax1.set_xscale(xscale)
    ax1.set_yscale(yscale)
    ax1.legend()
    ax1.grid()

    resTrue = y1 - x1 * adjust1.beta[0] - adjust1.beta[1]
    resFalse = np.array(yres) - np.array(xres) * adjust1.beta[0] - adjust1.beta[1] if len(xres) > 0 else []
    ax2.axhline(0, c="red")
    ax2.axhline(stdy, c="orange", label=f"Intervalo de {tol}σ")
    ax2.axhline(-stdy, c="orange")
    ax2.scatter(x1, resTrue, c="black", s=s)
    ax2.grid(axis="x")
    ax2.legend()
    if len(xres) != 0:
        ax2.scatter(xres, resFalse, c="red", s=s)

    ax2.set_xlabel(rf"${xlabel}$")
    ax2.set_ylabel(rf"Resíduos ${ylabel}$")

    plt.subplots_adjust(hspace=0)
    plt.show()
    return adjust


def finalResidues(dataset, xFalse=[], yFalse=[], stdy=0, s=5):
    xTrue, yTrue = dataset.x, dataset.y
    adjust = dataset.adjust
    xlabel, ylabel = dataset.labelx, dataset.labely

    resTrue = yTrue - xTrue * adjust.beta[0] - adjust.beta[1]
    resFalse = np.array(yFalse) - np.array(xFalse) * adjust.beta[0] - adjust.beta[1] if len(xFalse) > 0 else []

    plt.figure(figsize=(12,8))
    plt.axhline(0, c="black", alpha=0.5)
    plt.axhline(stdy, c="orange", label="Intervalo {} Desvio Padrão".format(stdy))
    plt.axhline(-stdy, c="orange")
    plt.scatter(xTrue, resTrue, c="black", label="Pontos Experimentais", s=s)
    if len(xFalse) > 0:
        plt.scatter(xFalse, resFalse, c="red", label="Pontos Experimentais Rejeitados", s=s)
    plt.xlabel(rf'${xlabel}$')
    plt.ylabel(rf"$Res$ {ylabel}")
    plt.title("Resíduos E")
    plt.legend()
    plt.show()


def fullLinAnalysis(dataset, separate=True, tol=1, xscale='linear', yscale='linear', s=5, beta0=None):
    x, y = dataset.x, dataset.y
    xerr, yerr = dataset.ux, dataset.uy
    title, xlabel, ylabel = dataset.titulo, dataset.labelx, dataset.labely
    
    if beta0 is not None:
        adjust = dataset.calculate_adjust(beta0)
    else:
        adjust = dataset.adjust

    res = y - x * adjust.beta[0] - adjust.beta[1]
    stdy = np.std(res) * tol

    stdy_thresh = max(stdy, 1e-12)
    yTrue = y[abs(res) <= stdy_thresh]
    yFalse = y[abs(res) > stdy_thresh]

    xTrue = x[abs(res) <= stdy_thresh]
    xFalse = x[abs(res) > stdy_thresh]

    yerrTrue = yerr[abs(res) <= stdy_thresh]
    xerrTrue = xerr[abs(res) <= stdy_thresh]

    beta_for_true = beta0 if beta0 is not None else adjust.beta
    dataset_true = DataSet(xTrue, yTrue, xerrTrue, yerrTrue, title, xlabel, ylabel, dataset.fit_type, beta0=beta_for_true)

    if separate:
        adjustFinal = plotFinal(dataset_true, xFalse, yFalse, xscale=xscale, yscale=yscale, s=s)
        finalResidues(dataset_true, xFalse, yFalse, stdy, s=s)
        return adjustFinal
    else:
        adjustFinal = plotFinalwResidues(dataset_true, xFalse, yFalse, adjust1=adjust, stdy=stdy, xscale=xscale, yscale=yscale, s=s, tol=tol)
        return adjustFinal


def plotColumnFullLinReg(datasets, tol=1):
    fig, axs = plt.subplots(len(datasets), 2, figsize=(18, len(datasets) * 7))
    fig.subplots_adjust(hspace=0.3, wspace=0.3)
    axsIter = iter(axs.flat) if hasattr(axs, 'flat') else iter([axs[0], axs[1]])
    adjusts = []

    for ds in datasets:
        x, y = ds.x, ds.y
        xerr, yerr = ds.ux, ds.uy
        title, xlabel, ylabel = ds.titulo, ds.labelx, ds.labely
        
        ax = next(axsIter)
        adjust = ds.adjust

        res = y - x * adjust.beta[0] - adjust.beta[1]
        stdy = np.std(res) * tol

        stdy_thresh = max(stdy, 1e-12)
        yTrue = y[abs(res) <= stdy_thresh]
        yFalse = y[abs(res) > stdy_thresh]

        xTrue = x[abs(res) <= stdy_thresh]
        xFalse = x[abs(res) > stdy_thresh]

        yerrTrue = yerr[abs(res) <= stdy_thresh]
        xerrTrue = xerr[abs(res) <= stdy_thresh]

        ax.errorbar(xTrue, yTrue, xerr=xerrTrue, yerr=yerrTrue, c="black", fmt="o", label="Pontos Experimentais")
        ds_true = DataSet(xTrue, yTrue, xerrTrue, yerrTrue, title, xlabel, ylabel, ds.fit_type)
        adjustTrue = ds_true.adjust
        adjusts.append(adjustTrue)

        if len(xFalse) == 0:
            x_plot = np.linspace(min(xTrue), max(xTrue), 100)
        else:
            x_plot = np.linspace(min(min(xTrue), min(xFalse)), max(max(xTrue), max(xFalse)), 100)

        y_plot = ds.fit_type(adjustTrue.beta, x_plot)
        ax.plot(x_plot, y_plot, c="orange", label=getPolynomialLabel2(adjustTrue.beta, adjustTrue.sd_beta, xlabel, ylabel))
        if len(xFalse) != 0:
            ax.plot(xFalse, yFalse, c="red", marker="o", ls="", label="Pontos Experimentais Rejeitados")

        ax.set_title(rf"${title}$")
        ax.set_xlabel(rf"${xlabel}$")
        ax.set_ylabel(rf"${ylabel}$")
        ax.legend()
        ax.grid()

        ax = next(axsIter)

        resTrue = yTrue - xTrue * adjust.beta[0] - adjust.beta[1]
        resFalse = yFalse - xFalse * adjust.beta[0] - adjust.beta[1]

        ax.axhline(0, c="black", alpha=0.5)
        ax.axhline(stdy, c="orange", label=f"Intervalo {tol}$\\sigma$")
        ax.axhline(-stdy, c="orange")
        ax.plot(xTrue, resTrue, c="black", marker="o", ls="", label="Pontos Experimentais")
        ax.plot(xFalse, resFalse, c="red", marker="o", ls="", label="Pontos Rejeitados")
        ax.set_xlabel(rf'${xlabel}$')
        ax.set_ylabel(rf"$Res \quad {ylabel}$")
        ax.set_title(fr"$Resíduos \quad {ylabel.split('(')[0]}$")
        ax.legend()
        ax.grid()
        
    return adjusts


def _draw_vlines(ax1, ax2, vlines, vlines_label, default_color="gray", linestyle="--"):
    """Draw a set of vertical reference lines on ax1 (and ax2 if present)."""
    if vlines is None:
        return
    vlines_iter = [vlines] if np.isscalar(vlines) else vlines
    is_label_list = isinstance(vlines_label, (list, tuple, np.ndarray))
    shared_label_used = False
    for idx, item in enumerate(vlines_iter):
        if isinstance(item, (tuple, list, np.ndarray)):
            xv = item[0]
            lbl = item[1] if len(item) > 1 else None
            vc = item[2] if len(item) > 2 else default_color
        else:
            xv = item
            lbl = None
            vc = default_color

        if xv is None or np.isnan(xv):
            continue

        if lbl is None:
            if is_label_list:
                lbl = vlines_label[idx] if idx < len(vlines_label) else None
            elif isinstance(vlines_label, str) and vlines_label and not shared_label_used:
                lbl = vlines_label
                shared_label_used = True

        ax1.axvline(xv, color=vc, linestyle=linestyle, linewidth=1.2, alpha=0.8, label=lbl)
        if ax2 is not None:
            ax2.axvline(xv, color=vc, linestyle=linestyle, linewidth=1.2, alpha=0.8)


def plotMultipleReg(datasets, colors, legends="Pontos Experimentais", regressions=False, tol=1, xscale='linear', yscale='linear', errorbars=True, residuals=True, residuos=None, s=None, markersize=None, point_size=None, line=False, lines=False, linha=False, linhas=False, linewidth=None, lw=None, showmax=False, show_max=False, mostramax=False, mostra_max=False, vlines=None, vlines_label="Linhas verticais", vlines_legend=None, vlines_color="gray", vlines2=None, vlines2_label="Linhas verticais 2", vlines2_legend=None, vlines2_color="green"):
    if vlines_legend is not None:
        vlines_label = vlines_legend
    if vlines2_legend is not None:
        vlines2_label = vlines2_legend
    if residuos is not None:
        residuals = residuos
    if point_size is not None:
        s = point_size
    elif markersize is not None:
        s = markersize

    if lw is not None:
        linewidth = lw

    as_line = line or lines or linha or linhas
    showmax = showmax or show_max or mostramax or mostra_max

    extra_eb = {"markersize": s} if s is not None else {}
    extra_sc = {"s": s} if s is not None else {}
    extra_line = {"linewidth": linewidth} if linewidth is not None else {}

    if residuals:
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 10), gridspec_kw={'height_ratios': [3, 1]}, sharex=True)
        ax2.axhline(0, c="red")
    else:
        fig, ax1 = plt.subplots(1, 1, figsize=(12, 8))
        ax2 = None

    regs = np.zeros([len(datasets)], dtype=object)
    max_points = []

    if legends == "Pontos Experimentais":
        legends = ["Pontos Experimentais"] * len(datasets)

    first_ds = datasets[0]
    title, xlabel, ylabel = first_ds.titulo, first_ds.labelx, first_ds.labely

    for i in range(len(datasets)):
        ds = datasets[i]
        x = ds.x[~np.isnan(ds.x)]
        y = ds.y[~np.isnan(ds.y)]
        xerr = ds.ux[~np.isnan(ds.x)]
        yerr = ds.uy[~np.isnan(ds.y)]
        color = colors[i]

        adjust = ds.adjust
        regs[i] = adjust

        if showmax and len(y) > 0:
            idx_max = np.argmax(y)
            max_points.append((x[idx_max], y[idx_max], color))

        if as_line:
            ax1.plot(x, y, c=color, label=legends[i], **extra_line)
        elif errorbars:
            ax1.errorbar(x, y, xerr=xerr, yerr=yerr, c=color, fmt="o", label=legends[i], **extra_eb)
        else:
            ax1.scatter(x, y, c=color, label=legends[i], **extra_sc)

        xLin = np.linspace(np.min(x), np.max(x), 50)
        yLin = ds.fit_type(adjust.beta, xLin)
        if regressions:
            ax1.plot(xLin, yLin, c=color, label=getPolynomialLabel2(adjust.beta, adjust.sd_beta, xlabel, ylabel))

        if residuals and ax2 is not None:
            res = y - ds.fit_type(adjust.beta, x)
            if as_line:
                ax2.plot(x, res, c=color, **extra_line)
            elif errorbars:
                ax2.errorbar(x, res, yerr=yerr, c=color, fmt="o", **extra_eb)
            else:
                ax2.scatter(x, res, c=color, **extra_sc)

            if tol is not None and tol > 0:
                stdy = np.std(res) * tol
                label_sig = f"Intervalo de {tol}σ ({legends[i]})" if len(datasets) > 1 else f"Intervalo de {tol}σ"
                ax2.axhline(stdy, c=color, label=label_sig, alpha=0.5)
                ax2.axhline(-stdy, c=color, alpha=0.5)

    _draw_vlines(ax1, ax2, vlines, vlines_label, default_color=vlines_color, linestyle="--")
    _draw_vlines(ax1, ax2, vlines2, vlines2_label, default_color=vlines2_color, linestyle="-.")

    ax1.set_title(rf"${title}$")
    ax1.set_ylabel(rf"${ylabel}$")
    ax1.set_xscale(xscale)
    ax1.set_yscale(yscale)
    ax1.legend()
    ax1.grid()

    if residuals and ax2 is not None:
        ax2.set_xlabel(rf"${xlabel}$")
        ax2.set_ylabel(rf"Resíduos ${ylabel}$")
        ax2.grid()
        if tol is not None and tol > 0:
            ax2.legend()
        plt.subplots_adjust(hspace=0)
    else:
        ax1.set_xlabel(rf"${xlabel}$")

    if showmax and len(max_points) > 0:
        target_ax = ax2 if (residuals and ax2 is not None) else ax1

        ylim1 = ax1.get_ylim()
        ymin1 = ylim1[0]
        for xm, ym, col in max_points:
            ax1.plot([xm, xm], [ymin1, ym], color=col, linestyle="--", linewidth=1.5, alpha=0.85, zorder=2)
        ax1.set_ylim(ylim1)

        if residuals and ax2 is not None:
            ylim2 = ax2.get_ylim()
            for xm, ym, col in max_points:
                ax2.plot([xm, xm], ylim2, color=col, linestyle="--", linewidth=1.5, alpha=0.85, zorder=2)
            ax2.set_ylim(ylim2)

        xlim = target_ax.get_xlim()
        x_range = abs(xlim[1] - xlim[0]) if xlim[1] != xlim[0] else 1.0
        current_ticks = [t for t in target_ax.get_xticks() if xlim[0] <= t <= xlim[1]]

        def format_tick(val):
            if x_range >= 50:
                return f"{val:.1f}".rstrip('0').rstrip('.') if abs(val - round(val)) > 1e-3 else f"{int(round(val))}"
            elif x_range >= 5:
                return f"{val:.2f}".rstrip('0').rstrip('.')
            elif x_range >= 0.5:
                return f"{val:.3f}".rstrip('0').rstrip('.')
            else:
                return f"{val:.4f}".rstrip('0').rstrip('.')

        filtered_ticks = [t for t in current_ticks if all(abs(t - xm[0]) > 0.03 * x_range for xm in max_points)]
        all_ticks = sorted(list(set(filtered_ticks + [xm[0] for xm in max_points])))

        labels = [format_tick(t) for t in all_ticks]
        target_ax.set_xticks(all_ticks, labels=labels)
        target_ax.set_xlim(xlim)

        for tick_val, lbl in zip(all_ticks, target_ax.get_xticklabels()):
            for xm, ym, col in max_points:
                if abs(tick_val - xm) < 1e-5:
                    lbl.set_color(col)
                    lbl.set_fontweight('bold')

    plt.show()

    return regs


def plotColumnReg(datasets, tol=1):
    fig, axs = plt.subplots(len(datasets), 2, figsize=(18, len(datasets) * 7))
    fig.subplots_adjust(hspace=0.3, wspace=0.3)
    axsIter = iter(axs.flat) if hasattr(axs, 'flat') else iter([axs[0], axs[1]])
    adjusts = []

    for ds in datasets:
        x, y = ds.x, ds.y
        xerr, yerr = ds.ux, ds.uy
        title, xlabel, ylabel = ds.titulo, ds.labelx, ds.labely
        func = ds.fit_type
        ax = next(axsIter)

        adjust = ds.adjust
        res = y - x * adjust.beta[0] - adjust.beta[1]
        stdy = np.std(res) * tol

        stdy_thresh = max(stdy, 1e-12)
        yTrue = y[abs(res) <= stdy_thresh]
        yFalse = y[abs(res) > stdy_thresh]

        xTrue = x[abs(res) <= stdy_thresh]
        xFalse = x[abs(res) > stdy_thresh]

        yerrTrue = yerr[abs(res) <= stdy_thresh]
        xerrTrue = xerr[abs(res) <= stdy_thresh]

        ax.errorbar(xTrue, yTrue, xerr=xerrTrue, yerr=yerrTrue, c="black", fmt="o", label="Pontos Experimentais")
        ds_true = DataSet(xTrue, yTrue, xerrTrue, yerrTrue, title, xlabel, ylabel, func)
        adjustTrue = ds_true.adjust
        adjusts.append(adjustTrue)

        if len(xFalse) == 0:
            x_plot = np.linspace(min(xTrue), max(xTrue), 100)
        else:
            x_plot = np.linspace(min(min(xTrue), min(xFalse)), max(max(xTrue), max(xFalse)), 100)

        y_plot = func(adjustTrue.beta, x_plot)
        ax.plot(x_plot, y_plot, c="orange", label=getPolynomialLabel2(adjustTrue.beta, adjustTrue.sd_beta, xlabel, ylabel))
        if len(xFalse) != 0:
            ax.plot(xFalse, yFalse, c="red", marker="o", ls="", label="Pontos Experimentais Rejeitados")

        ax.set_title(rf"${title}$")
        ax.set_xlabel(rf"${xlabel}$")
        ax.set_ylabel(rf"${ylabel}$")
        ax.legend()
        ax.grid()

        ax = next(axsIter)

        resTrue = yTrue - xTrue * adjust.beta[0] - adjust.beta[1]
        resFalse = yFalse - xFalse * adjust.beta[0] - adjust.beta[1]

        ax.axhline(0, c="black", alpha=0.5)
        ax.axhline(stdy, c="orange", label=f"Intervalo {tol}$\\sigma$")
        ax.axhline(-stdy, c="orange")
        ax.plot(xTrue, resTrue, c="black", marker="o", ls="", label="Pontos Experimentais")
        ax.plot(xFalse, resFalse, c="red", marker="o", ls="", label="Pontos Rejeitados")
        ax.set_xlabel(rf'${xlabel}$')
        ax.set_ylabel(rf"$Res \quad {ylabel}$")
        ax.set_title(fr"$Resíduos \quad {ylabel.split('(')[0]}$")
        ax.legend()
        ax.grid()
        
    return adjusts


def plot(dataset, label="Dados", color="black", hlines=None, vlines=None, meanAndStd=False, xscale="linear", yscale="linear",
         tipo="pontos", line=False, linha=False, lines=False, linhas=False,
         linewidth=None, lw=None, linestyle=None, ls=None,
         s=None, point_size=None, markersize=None, errorbars=True,
         kind=None, mode=None, fmt=None, **kwargs):
    plt.figure(figsize=(10, 6))

    as_line = False
    if line or linha or lines or linhas:
        as_line = True

    t = tipo or kind or mode
    if isinstance(t, str):
        if t.lower() in ["linha", "line", "l", "-", "lines"]:
            as_line = True
        elif t.lower() in ["pontos", "ponto", "points", "point", "p", "o", "scatter"]:
            as_line = False
    elif isinstance(t, bool):
        as_line = t

    if isinstance(label, str) and label.lower() in ["linha", "line"]:
        as_line = True
        label = "Dados"
    elif isinstance(label, str) and label.lower() in ["pontos", "points"]:
        as_line = False
        label = "Dados"

    if fmt is not None:
        if "-" in fmt and "o" not in fmt:
            as_line = True
        elif "o" in fmt and "-" not in fmt:
            as_line = False

    extra_line = {}
    if linewidth is not None:
        extra_line["linewidth"] = linewidth
    elif lw is not None:
        extra_line["linewidth"] = lw
    if linestyle is not None:
        extra_line["linestyle"] = linestyle
    elif ls is not None:
        extra_line["linestyle"] = ls

    pt_size = s if s is not None else (point_size if point_size is not None else markersize)

    if as_line:
        plt.plot(dataset.x, dataset.y, c=color, label=label, **extra_line)
    else:
        if not errorbars or (dataset.ux is None and dataset.uy is None):
            sc_kwargs = {"s": pt_size} if pt_size is not None else {}
            plt.scatter(dataset.x, dataset.y, c=color, label=label, **sc_kwargs)
        else:
            eb_kwargs = {"capsize": 4}
            if pt_size is not None:
                eb_kwargs["markersize"] = pt_size
            plt.errorbar(dataset.x, dataset.y, xerr=dataset.ux, yerr=dataset.uy, fmt="o" if fmt is None else fmt, c=color, label=label, **eb_kwargs)

    if hlines is not None:
        for i in hlines:
            c = i[2] if len(i) > 2 else "red"
            lbl = i[1] if len(i) > 1 else None
            plt.axhline(i[0], color=c, label=lbl)

    if vlines is not None:
        labels_vistos = set()

        for i in vlines:
            x = i[0]
            lbl = i[1] if len(i) > 1 else None
            c = i[2] if len(i) > 2 else "red"
            agrupar = bool(i[3]) if len(i) > 3 else False

            if agrupar:
                if lbl in labels_vistos:
                    lbl_efetivo = None
                else:
                    lbl_efetivo = lbl
                    labels_vistos.add(lbl)
            else:
                lbl_efetivo = lbl

            plt.axvline(x, color=c, label=lbl_efetivo, ls="--")

    if meanAndStd:
        plt.axhline(np.mean(dataset.y), color="red", label=f"Média {np.mean(dataset.y):.2e}")
        plt.axhline(np.mean(dataset.y) + np.std(dataset.y), color="orange", label=f"Desvio Padrão {np.std(dataset.y):.2e}")
        plt.axhline(np.mean(dataset.y) - np.std(dataset.y), color="orange")

    plt.title(fr"${dataset.titulo}$")
    plt.xlabel(fr"${dataset.labelx}$")
    plt.ylabel(fr"${dataset.labely}$")
    plt.xscale(xscale)
    plt.yscale(yscale)
    plt.legend()
    plt.grid()
    plt.show()


def _calculate_hist_bins(data, bins="auto", intcentered=False, AllN=False):
    if AllN:
        try:
            arr_np = np.asarray(data)
            if (
                arr_np.size == 0
                or not np.issubdtype(arr_np.dtype, np.number)
                or not np.all(np.isfinite(arr_np))
                or not bool(np.all(arr_np == np.floor(arr_np)))
            ):
                raise ValueError("Not all values are integers")
        except Exception as e:
            if str(e) == "Not all values are integers":
                raise
            raise ValueError("Not all values are integers")

        min_val = int(np.min(data))
        max_val = int(np.max(data))
        if min_val == max_val:
            return np.array([min_val - 0.5, min_val + 0.5]) if intcentered else np.array([min_val, min_val + 1])
        if intcentered:
            return np.arange(min_val - 0.5, max_val + 1.5, 1)
        else:
            return np.arange(min_val, max_val + 2, 1)

    if intcentered:
        if isinstance(bins, (list, tuple, np.ndarray)):
            b_arr = np.asarray(bins, dtype=float)
            centers = (b_arr[:-1] + b_arr[1:]) / 2.0
            if np.all(centers == np.floor(centers)):
                return b_arr
            shift = np.round(centers[0]) - centers[0]
            shifted = b_arr + shift
            w = np.diff(b_arr)[0] if len(b_arr) > 1 else 1.0
            while np.min(data) < shifted[0]:
                shifted = np.insert(shifted, 0, shifted[0] - w)
            while np.max(data) > shifted[-1]:
                shifted = np.append(shifted, shifted[-1] + w)
            return shifted
        else:
            b_edges = np.histogram_bin_edges(data, bins=bins)
            raw_w = (b_edges[-1] - b_edges[0]) / max(1, len(b_edges) - 1)
            step = max(1, int(round(raw_w)))
            min_val = np.min(data)
            max_val = np.max(data)
            c_start = int(round(min_val))
            while c_start - 0.5 * step > min_val:
                c_start -= step
            c_end = int(round(max_val))
            while c_end + 0.5 * step < max_val:
                c_end += step
            centers = np.arange(c_start, c_end + step, step)
            actual = np.append(centers - 0.5 * step, centers[-1] + 0.5 * step)
            return actual

    return np.histogram_bin_edges(data, bins=bins) if isinstance(bins, str) else bins


def plotHist(dataset, bins="auto", axis="y", label="Histograma", color="#4C7BB8", edgecolor="black", alpha=0.7, density=False, normalize=False, meanAndStd=False, gaussian=False, poisson=False, intcentered=False, AllN=False, vlines=None, title=None, xlabel=None, ylabel=None):
    plt.figure(figsize=(12, 8))
    
    if hasattr(dataset, "y") and hasattr(dataset, "x"):
        data = dataset.y if axis == "y" else dataset.x
    else:
        data = np.asarray(dataset)
    
    weights = np.ones(len(data)) / len(data) if normalize else None
    d = False if normalize else density
    actual_bins = _calculate_hist_bins(data, bins=bins, intcentered=intcentered, AllN=AllN)
    counts, bin_edges, patches = plt.hist(data, bins=actual_bins, weights=weights, color=color, edgecolor=edgecolor, alpha=alpha, density=d, label=label)

    if vlines is not None:
        for i in vlines:
            c = i[2] if len(i) > 2 else "red"
            plt.axvline(i[0], color=c, label=i[1])

    if meanAndStd:
        mean_val = np.mean(data)
        std_val = np.std(data)
        plt.axvline(mean_val, color="red", linewidth=2, label=f"Média {mean_val:.2e}")
        plt.axvline(mean_val + std_val, color="orange", linestyle="--", linewidth=1.5, label=f"Desvio Padrão {std_val:.2e}")
        plt.axvline(mean_val - std_val, color="orange", linestyle="--", linewidth=1.5)

    if gaussian:
        mu = np.mean(data)
        sigma = np.std(data)
        if sigma > 0:
            xg = np.linspace(min(data), max(data), 200)
            yg = (1 / (sigma * np.sqrt(2 * np.pi))) * np.exp(-0.5 * ((xg - mu) / sigma) ** 2)
            bin_width = np.diff(bin_edges)[0] if len(bin_edges) > 1 else 1.0
            if normalize:
                yg *= bin_width
            elif not density:
                yg *= len(data) * bin_width
            plt.plot(xg, yg, color="red", linewidth=2, label=f"Gaussiana ($\\mu={mu:.2e}$, $\\sigma={sigma:.2e}$)")

    if poisson:
        mu = np.mean(data)
        if mu > 0:
            k_min = max(0, int(np.floor(np.min(data))))
            k_max = int(np.ceil(np.max(data)))
            k_min = min(k_min, max(0, int(np.floor(mu - 3 * np.sqrt(mu)))))
            k_max = max(k_max, int(np.ceil(mu + 3 * np.sqrt(mu))))
            k = np.arange(k_min, k_max + 1)

            try:
                from scipy.stats import poisson as sp_poisson
                yp = sp_poisson.pmf(k, mu)
            except Exception:
                from scipy.special import gammaln
                yp = np.exp(k * np.log(mu) - mu - gammaln(k + 1))

            bin_width = np.diff(bin_edges)[0] if len(bin_edges) > 1 else 1.0
            if normalize:
                yp_plot = yp * bin_width
            elif not density:
                yp_plot = yp * len(data) * bin_width
            else:
                yp_plot = yp / bin_width if bin_width > 0 else yp

            plt.plot(k, yp_plot, color="orange", marker="o" if len(k) <= 50 else "", markersize=4, linewidth=1.8, label=f"Poisson ($\\lambda={mu:.2e}$)")

    t = title if title is not None else getattr(dataset, "titulo", "Histograma")
    lx = xlabel if xlabel is not None else (getattr(dataset, "labely", "y") if axis == "y" else getattr(dataset, "labelx", "x"))
    if ylabel is not None:
        ly = ylabel
    elif normalize:
        ly = "Probabilidade"
    elif density:
        ly = "Densidade de Probabilidade"
    else:
        ly = "Frequência"

    plt.title(fr"${t}$" if not str(t).startswith("$") else t)
    plt.xlabel(fr"${lx}$" if not str(lx).startswith("$") else lx)
    plt.ylabel(ly)
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.show()

    return counts, bin_edges, patches


plotHistogram = plotHist
plotHistograma = plotHist


def plotMultiHist(datasets, nrows=None, ncols=None, bins="auto", axis="y", color="#4C7BB8", edgecolor="black", alpha=0.7, density=False, normalize=False, meanAndStd=False, gaussian=False, poisson=False, intcentered=False, AllN=False, figsize=None, titles=None, xlabels=None, ylabels=None):
    N = len(datasets)
    if N == 0:
        return None, None

    if nrows is None and ncols is None:
        if N == 1:
            nrows, ncols = 1, 1
        else:
            ncols = 2
            nrows = int(np.ceil(N / ncols))
    elif nrows is not None and ncols is None:
        ncols = int(np.ceil(N / nrows))
    elif ncols is not None and nrows is None:
        nrows = int(np.ceil(N / ncols))

    if figsize is None:
        figsize = (ncols * 7, nrows * 4.5)

    fig, axs = plt.subplots(nrows, ncols, figsize=figsize)
    
    if isinstance(axs, np.ndarray):
        axes_list = list(axs.flat)
    else:
        axes_list = [axs]

    for i, ax in enumerate(axes_list):
        if i >= N:
            ax.set_visible(False)
            continue

        ds = datasets[i]
        if hasattr(ds, "y") and hasattr(ds, "x"):
            data = ds.y if axis == "y" else ds.x
        else:
            data = np.asarray(ds)

        b = bins[i] if isinstance(bins, list) and len(bins) > i else bins
        c = color[i] if isinstance(color, list) and len(color) > i else color
        int_c = intcentered[i] if isinstance(intcentered, list) and len(intcentered) > i else intcentered
        all_n = AllN[i] if isinstance(AllN, list) and len(AllN) > i else AllN
        lbl = getattr(ds, "titulo", None)
        if not lbl:
            lbl = f"Dataset {i+1}"

        weights = np.ones(len(data)) / len(data) if normalize else None
        d = False if normalize else density
        actual_b = _calculate_hist_bins(data, bins=b, intcentered=int_c, AllN=all_n)
        counts, bin_edges, patches = ax.hist(data, bins=actual_b, weights=weights, color=c, edgecolor=edgecolor, alpha=alpha, density=d, label=fr"${lbl}$")

        if meanAndStd:
            mean_val = np.mean(data)
            std_val = np.std(data)
            ax.axvline(mean_val, color="red", linewidth=2, label=f"Média {mean_val:.2e}")
            ax.axvline(mean_val + std_val, color="orange", linestyle="--", linewidth=1.5, label=f"Desvio {std_val:.2e}")
            ax.axvline(mean_val - std_val, color="orange", linestyle="--", linewidth=1.5)

        if gaussian:
            mu = np.mean(data)
            sigma = np.std(data)
            if sigma > 0:
                xg = np.linspace(min(data), max(data), 200)
                yg = (1 / (sigma * np.sqrt(2 * np.pi))) * np.exp(-0.5 * ((xg - mu) / sigma) ** 2)
                bin_width = np.diff(bin_edges)[0] if len(bin_edges) > 1 else 1.0
                if normalize:
                    yg *= bin_width
                elif not density:
                    yg *= len(data) * bin_width
                ax.plot(xg, yg, color="red", linewidth=2, label=f"Gaussiana ($\\mu={mu:.2e}$, $\\sigma={sigma:.2e}$)")

        if poisson:
            mu = np.mean(data)
            if mu > 0:
                k_min = max(0, int(np.floor(np.min(data))))
                k_max = int(np.ceil(np.max(data)))
                k_min = min(k_min, max(0, int(np.floor(mu - 3 * np.sqrt(mu)))))
                k_max = max(k_max, int(np.ceil(mu + 3 * np.sqrt(mu))))
                k = np.arange(k_min, k_max + 1)

                try:
                    from scipy.stats import poisson as sp_poisson
                    yp = sp_poisson.pmf(k, mu)
                except Exception:
                    from scipy.special import gammaln
                    yp = np.exp(k * np.log(mu) - mu - gammaln(k + 1))

                bin_width = np.diff(bin_edges)[0] if len(bin_edges) > 1 else 1.0
                if normalize:
                    yp_plot = yp * bin_width
                elif not density:
                    yp_plot = yp * len(data) * bin_width
                else:
                    yp_plot = yp / bin_width if bin_width > 0 else yp

                ax.plot(k, yp_plot, color="orange", marker="o" if len(k) <= 50 else "", markersize=4, linewidth=1.8, label=f"Poisson ($\\lambda={mu:.2e}$)")

        t = titles[i] if (isinstance(titles, list) and len(titles) > i) else (titles if titles is not None else getattr(ds, "titulo", f"Dataset {i+1}"))
        lx = xlabels[i] if (isinstance(xlabels, list) and len(xlabels) > i) else (xlabels if xlabels is not None else (getattr(ds, "labely", "y") if axis == "y" else getattr(ds, "labelx", "x")))
        if ylabels is not None:
            ly = ylabels[i] if isinstance(ylabels, list) and len(ylabels) > i else ylabels
        elif normalize:
            ly = "Probabilidade"
        elif density:
            ly = "Densidade"
        else:
            ly = "Frequência"

        ax.set_title(fr"${t}$" if not str(t).startswith("$") else t)
        ax.set_xlabel(fr"${lx}$" if not str(lx).startswith("$") else lx)
        ax.set_ylabel(fr"{ly}")
        ax.legend()
        ax.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.show()

    return fig, axs


plotMultiHistogram = plotMultiHist
plotMultiHistograma = plotMultiHist
plotHistogramas = plotMultiHist

