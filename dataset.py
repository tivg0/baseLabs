import numpy as np
from scipy.odr import RealData, Model, ODR

try:
    from .functions import lin, quadratic
except ImportError:
    from functions import lin, quadratic

def _run_odr(func, x, y, ux, uy, beta0):
    """Run ODR and fall back to cov_beta standard errors when sd_beta is zero."""
    mod = Model(func)
    data1 = RealData(x, y, ux, uy)
    output = ODR(data1, mod, beta0).run()
    cov_std = np.sqrt(np.maximum(np.diag(output.cov_beta), 0.0))
    if np.isclose(output.res_var, 0.0, atol=1e-15):
        output.sd_beta = cov_std
    else:
        output.sd_beta = np.where(output.sd_beta == 0, cov_std, output.sd_beta)
    return output


class DataSet:
    """
    Classe que representa um conjunto de dados experimentais, com incertezas,
    rótulos para gráficos e ajuste ODR (scipy) calculado automaticamente.
    """
    def __init__(self, x, y, ux, uy, titulo, labelx, labely, fit_type=lin, beta0=None):
        self.x = np.array(x, dtype=float)
        self.y = np.array(y, dtype=float)
        
        if isinstance(ux, (int, float)):
            self.ux = np.full(len(self.x), float(ux))
        else:
            self.ux = np.array(ux, dtype=float)
            
        if isinstance(uy, (int, float)):
            self.uy = np.full(len(self.y), float(uy))
        else:
            self.uy = np.array(uy, dtype=float)
            
        self.titulo = titulo
        self.labelx = labelx
        self.labely = labely
        self.fit_type = fit_type
        
        self.beta0 = beta0
        self.adjust = self.calculate_adjust(beta0)
        
    def calculate_adjust(self, beta0=None):
        if beta0 is None:
            if hasattr(self, 'beta0') and self.beta0 is not None:
                beta0 = self.beta0
            elif self.fit_type == quadratic:
                try:
                    beta0 = list(np.polyfit(self.x, self.y, 2))
                except Exception:
                    beta0 = [1, 1, 1]
            elif self.fit_type == lin:
                try:
                    beta0 = list(np.polyfit(self.x, self.y, 1))
                except Exception:
                    beta0 = [1, 1]
        return _run_odr(self.fit_type, self.x, self.y, self.ux, self.uy, beta0)

    def __repr__(self):
        return f"<DataSet '{self.titulo}': len={len(self.x)}, fit={self.fit_type.__name__}>"

# Alias para flexibilidade de escrita
Dataset = DataSet
