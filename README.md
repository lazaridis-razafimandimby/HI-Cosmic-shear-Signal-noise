# Code for my project on "Probing Dark Energy with 3×2-Point Statistics: Synergies Between HIRAX and LSST"

![All spectra and noise](figures/spectra_and_noise.png?raw=true "All spectra and noise")

| HI and thermal noise | Cosmic shear and shape noise | HI × cosmic shear |
|---|---|---|
| ![HI](figures/hi_signal_noise.png) | ![shear](figures/shear_signal_noise.png) | ![cross](figures/cross_spectrum.png) |

## About the Repository
This repository contains the code to compute the angular power spectra of the 3×2-point analysis between the 21 cm intensity mapping survey **HIRAX** and the cosmic shear survey **LSST**: the HI power spectrum, the cosmic shear power spectrum and their cross-spectrum, together with the thermal noise (HIRAX) and the shape noise (LSST). These are combined into a single signal-to-noise ratio (SNR) using a Gaussian covariance.

To reproduce the results, please run with Jupyter Notebook `signal_noise.ipynb`. It contains the equations, the references and the explanations of every step, and it re-creates the figures. The figures are also listed in the folder `figures`. Alternatively, `python main.py` runs the same computation with the `hi_shear` package, shows the plots and prints the SNR.

The matter power spectrum and the linear growth factor are included as `P_matter_z0.csv` and `D_z.csv`. To regenerate them (this runs CAMB), use `python matter_power_Dz.py`.

## Setup used
- Limber approximation, with the linear matter power spectrum from [CAMB](https://camb.readthedocs.io/en/latest/CAMBdemo.html) and the linear growth factor.
- Non-tomographic cosmic shear (one wide source bin), and fitting formulas for the HI brightness temperature and the HI bias.
- ΛCDM ($w_0 = -1$, $w_a = 0$), $H_0 = 67.5$, redshift range $0.8 \le z \le 2.5$, $f_{\mathrm{sky}} = 0.36$.
- HIRAX: 1024 dishes of 6 m, 10 000 h. LSST: $n_{\mathrm{eff}} = 26\ \mathrm{arcmin}^{-2}$, $\sigma_\epsilon = 0.26$.

**Next step:** Fisher matrix forecast for the dark energy parameters ($w_0$, $w_a$).


## Requirements

The scripts in this repository use the following packages / versions:
- Python:       3.12.11
- NumPy:        2.3.2 (version 2.0 or newer is needed, the code uses `np.trapezoid`)
- SciPy:        1.16.1
- Matplotlib:   3.10.5
- Astropy:      7.1.1
- CAMB:         1.6.2
- Pandas:       3.0.3

They can be installed with `pip install -r requirements.txt`.
