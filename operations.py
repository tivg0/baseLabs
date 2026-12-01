import re
import io
import numpy as np
from scipy.optimize import brentq
from scipy import signal as s
from scipy.odr import RealData, Model, ODR
import matplotlib.pyplot as plt

def derivativePolinomialCoefs(coefs):
    N = len(coefs)
    for i in range(0,N):
        coefs[i] *= (N-i)
    return coefs[1:]

def getData(filename, skip=1, delimiter="\t", encoding=None, **kwargs):
    if encoding is not None:
        with open(filename, 'r', encoding=encoding) as f:
            content = f.read()
    else:
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                content = f.read()
        except UnicodeDecodeError:
            with open(filename, 'r', encoding='latin1') as f:
                content = f.read()

    if delimiter != ",":
        content = content.replace(",", ".")

    return np.genfromtxt(io.StringIO(content), delimiter=delimiter, unpack=True, skip_header=skip, **kwargs)

def getAdjust(func_or_dataset, x=None, y=None, ux=None, uy=None, beta0=None):
    if hasattr(func_or_dataset, 'x') and hasattr(func_or_dataset, 'y'):
        dataset = func_or_dataset
        if beta0 is not None:
            return dataset.calculate_adjust(beta0)
        return dataset.adjust
    func = func_or_dataset
    if beta0 is None:
        beta0 = [1, 1]
    mod = Model(func)
    data1 = RealData(x, y, ux, uy)
    odr = ODR(data1, mod, beta0)
    output = odr.run()
    return output

def getPolynomialLabel(beta, x, y):
    x_clean = re.sub(r'\s+\([^\)]+\)$', '', x).strip()
    y_clean = re.sub(r'\s+\([^\)]+\)$', '', y).strip()
    if '(' in y_clean:
        s = rf"${y_clean} = "
    else:
        s = rf"${y_clean}({x_clean}) = "
    x = x_clean
    
    for i in range(len(beta)):
        coef_power = len(beta) - i - 1
        coef_value = beta[i]
        
        # Add + sign if positive and not the first term
        sign = "+" if coef_value >= 0 and i != 0 else ""

        formattedCoefValue = f'{coef_value:.3e}'.split('e')[0] 

        if ('e' in f'{coef_value:.3e}' and '00' not in f'{coef_value:.3e}'.split('e')[1]):
            formattedCoefValue += r'\times10^' + '{' + str(int(f'{coef_value:.3e}'.split('e')[1])) + '}'
        
        if coef_power > 1:
            term = rf"{sign}{formattedCoefValue}{x}^{coef_power}"
        elif coef_power == 1:
            term = rf"{sign}{formattedCoefValue}{x}"
        else:
            term = rf"{sign}{formattedCoefValue}"
        
        s += term
    
    s += "$"
    return s

def getTable(columns,data,title, firstcolumnShade, size):

    # Criar figura
    fig, ax = plt.subplots(figsize=size)  # ajusta o tamanho
    ax.axis('off')  # remove eixos

    # Criar tabela
    table = ax.table(cellText=data, colLabels=columns, loc='center', cellLoc='center')

    # Ajustar estilo
    table.auto_set_font_size(False)
    table.set_fontsize(12)
    table.scale(1.5, 3)  # escala horizontal e vertical

    # Colorir os headers (linha 0)
    for j in range(len(columns)):
        cell = table[(0, j)]
        cell.set_facecolor("#4C7BB8")   # verde
        cell.set_text_props(color="white", weight='bold')

    for i in range(1, len(data) + 1):  # começa em 1 por causa do header
        color = "#e0e0e0" if i % 2 == 0 else "white"
        for j in range(len(columns)):
            table[(i, j)].set_facecolor(color)

    # Colorir a primeira coluna (coluna 0, excluindo o header)
    if firstcolumnShade:
        for i_row in range(1, len(data)+1):
            cell = table[(i_row, 0)]
            cell.set_facecolor("#d8d8d8")   # cinza claro
            cell.set_text_props(weight='bold')

    # Título
    plt.title(title, fontsize=14, pad=20)

    plt.show()

def handleCientNot(x):
    new = f"{x:.3e}"
    if (new.endswith("00")):
        return new.split("e")[0]
    elif (new.endswith("-01") or new.endswith('-1')):
        new = f"{x:.4f}"
        return new
    elif (new.endswith("-02") or new.endswith('-2')):
        new = f"{x:.5f}"
        return new
    elif (new.endswith("01")):
        new = f"{x:.3f}"
        return new
    elif (new.endswith("02")):
        new = f"{x:.1f}"
        return new
    else:
        return new.split("e")[0] + r'\times10^' + '{' + str(int(f'{x:.3e}'.split('e')[1])) + '}'

def round_un(x, u):
    if u == 0 or np.isnan(u) or np.isnan(x):
        return np.array([x if not np.isnan(x) else 0.0, u if not np.isnan(u) else 0.0, 0])
    order = int(np.floor(np.log10(abs(u))))
    decimals = -(order - 1)
    
    u_rounded = round(u, decimals)
    x_rounded = round(x, decimals)
    
    return np.array([x_rounded, u_rounded, decimals])

def getPolynomialLabel2(beta, betastd, x, y):
    x_clean = re.sub(r'\s+\([^\)]+\)$', '', x).strip()
    y_clean = re.sub(r'\s+\([^\)]+\)$', '', y).strip()
    if '(' in y_clean:
        s = rf"${y_clean} = "
    else:
        s = rf"${y_clean}({x_clean}) = "
    x = x_clean
    
    for i in range(len(beta)):
        coef_power = len(beta) - i - 1
        c = round_un(beta[i], betastd[i])
        coef_value = c[0]
        sci_str = f"{coef_value:e}"
        exp = sci_str.split('e')[1] if 'e' in sci_str else '0'
        if abs(coef_value) < 9:
            n = int((c[2] - abs(int(exp))))
        else:
            n = int(c[2] + int(exp))
        n = max(0, n)
        
        sign = "+" if coef_value >= 0 and i != 0 else ""
        formattedCoefValue = f'{coef_value:.{n}e}'.split('e')[0] 
        if ('e' in f'{coef_value:.{n}e}' and '00' not in f'{coef_value:.{n}e}'.split('e')[1]):
            formattedCoefValue += r'\times10^' + '{' + str(int(f'{coef_value:.{n}e}'.split('e')[1])) + '}'
        
        if coef_power > 1:
            term = rf"{sign}{formattedCoefValue}{x}^{coef_power}"
        elif coef_power == 1:
            term = rf"{sign}{formattedCoefValue}{x}"
        else:
            term = rf"{sign}{formattedCoefValue}"
        
        s += term
    
    s += "$"
    return s

def getUncertainty(uxs):
    Is = []
    for ux in uxs:
        i = 0
        if ux < 1:
            while ux < 1:
                ux *= 10
                i += 1
        else:
            while ux > 1:
                ux /= 10
                i += 1
        Is.append(i)
    return np.array(Is, int)

def getSignAlg(xs, uxs=None):
    if hasattr(xs, 'x') and hasattr(xs, 'ux'):
        dataset = xs
        xs_arr = np.copy(dataset.x)
        uxs_arr = np.copy(dataset.ux)
    else:
        xs_arr = np.copy(xs)
        uxs_arr = np.copy(uxs)

    uncuxs = getUncertainty(uxs_arr)
    uncxs = getUncertainty(xs_arr)

    for i in range(len(xs_arr)):
        uxs_arr[i] = round(uxs_arr[i], uncuxs[i])
        if uxs_arr[i] < xs_arr[i]:
            xs_arr[i] = round(xs_arr[i], uncuxs[i])
        else:
            e = getUncertainty([xs_arr[i]])[0]
            xs_arr[i] = round(xs_arr[i], e)

    return [xs_arr, uxs_arr]

def fucknan(arr):
    return arr[~np.isnan(arr)]


def smooth(arr, fac):
    arr = np.asarray(arr)
    if fac <= 0:
        return arr.copy()
    window = 2 * fac + 1
    if len(arr) < window:
        return arr.copy()
    return np.convolve(arr, np.ones(window) / window, mode='valid')  
    
def filtrar_por_delta(array1, array2, delta):
    """
    Filtra o array1 mantendo apenas os elementos que diferem de menos do que 'delta' 
    de pelo menos um elemento do array2.
    """
    arr1 = np.asarray(array1)
    arr2 = np.asarray(array2)
    
    # Calcula a matriz de diferenças absolutas entre todos os elementos de arr1 e arr2
    # Dimensões da matriz: (tamanho de arr1, tamanho de arr2)
    diffs = np.abs(arr1[:, np.newaxis] - arr2)
    
    # Cria uma máscara booleana: verifica onde a diferença é menor que delta em cada linha
    mask = np.any(diffs < delta, axis=1)
    
    # Retorna apenas os elementos do array1 que cumprem a condição
    return arr1[mask]



def find_roots_brentq(func, x_min, x_max, n_grid=1000, args=(), tol=1e-12, maxiter=100):
    """
    Find roots of `func(x, *args)` on [x_min, x_max] using sign-bracketed brentq.

    Parameters
    ----------
    func : callable
        Scalar function f(x, *args) -> float.
    x_min, x_max : float
        Lower and upper bounds of the search interval.
    n_grid : int, optional
        Number of grid points used to bracket sign changes (default: 1000).
    args : tuple, optional
        Extra arguments passed to `func`.
    tol : float, optional
        Convergence tolerance passed to `brentq` (default: 1e-12).
    maxiter : int, optional
        Maximum iterations per bracket in `brentq` (default: 100).

    Returns
    -------
    np.ndarray
        Sorted 1D array of unique roots found within [x_min, x_max].
    """
    grid = np.linspace(x_min, x_max, n_grid)
    vals = np.array([func(x, *args) for x in grid], dtype=float)

    roots = []

    # Check if any grid points themselves hit (near) zero
    exact_idx = np.where(vals == 0.0)[0]
    for idx in exact_idx:
        roots.append(float(grid[idx]))

    # Scan adjacent intervals [grid[i], grid[i+1]] for sign changes
    for i in range(len(grid) - 1):
        f_a, f_b = vals[i], vals[i + 1]

        # Skip intervals with NaNs/infs or where a grid endpoint is already exact zero
        if not (np.isfinite(f_a) and np.isfinite(f_b)):
            continue
        if f_a == 0.0 or f_b == 0.0:
            continue

        if f_a * f_b < 0.0:
            root = brentq(
                func,
                grid[i],
                grid[i + 1],
                args=args,
                xtol=tol,
                maxiter=maxiter)
            roots.append(float(root))

    if not roots:
        return np.array([], dtype=float)

    roots = np.sort(np.array(roots, dtype=float))

    # Deduplicate roots that lie within `tol` of each other
    unique_roots = [roots[0]]
    for r in roots[1:]:
        if abs(r - unique_roots[-1]) > max(tol * 10, 1e-9):
            unique_roots.append(r)

    return np.array(unique_roots, dtype=float)

def largura_banda_picos(t, y, indices_picos, baseline=None, individual=False):
    """
    Calcula a FWHM média (em unidades de `t`) de vários picos num sinal.

    Parâmetros
    ----------
    t : array-like
        Vetor de tempo (assumido uniformemente espaçado).
    y : array-like
        Vetor de amplitude do sinal.
    indices_picos : array-like de int
        Índices em `y` correspondentes ao máximo de cada pico.
    baseline : float, opcional
        Nível de base do sinal. Se None, usa a mediana de `y`.

    Retorna
    -------
    fwhm_media : float
        Largura a meia altura média (na mesma unidade de `t`).
    fwhms : np.ndarray
        Largura a meia altura individual de cada pico.
    """
    t = np.asarray(t, dtype=float)
    y = np.asarray(y, dtype=float)
    indices_picos = np.asarray(indices_picos, dtype=int)

    if baseline is None:
        baseline = np.median(y)

    y_corr = y - baseline
    dt = np.mean(np.diff(t))

    # rel_height=0.5 mede a largura a metade da altura (FWHM)
    larguras_amostras, _, _, _ = s.peak_widths(y_corr, indices_picos, rel_height=0.5)
    fwhms = larguras_amostras * dt
    if individual is True:
        return float(np.mean(fwhms)), fwhms
    else:
        return float(np.mean(fwhms))