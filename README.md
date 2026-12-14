# Code for my project on "Probing Dark Energy with 3×2-Point Statistics: Synergies Between HIRAX and LSST"

![All spectra and noise](figures/spectra_and_noise.png "All spectra and noise")

**Total SNR = 173.69** over 55 ≤ ℓ ≤ 1817 (Δℓ = 54)

## About the Repository
This repository contains the code to compute the angular power spectra of the 3×2-point analysis between the 21 cm intensity mapping survey **HIRAX** and the cosmic shear survey **LSST**: the HI power spectrum, the cosmic shear power spectrum and their cross-spectrum, together with the thermal noise (HIRAX) and the shape noise (LSST). These are combined into a single signal-to-noise ratio (SNR) using a Gaussian covariance.

To reproduce the results, please run the Jupyter Notebook [`S&N_SNR.ipynb`](S%26N_SNR.ipynb). It contains the equations, the references and the explanations of every step, and it shows the plots inline. Alternatively, `python main.py` runs the same computation with the `hi_shear` package, shows the plots and prints the SNR (about 174).

The matter power spectrum and the linear growth factor are included as `P_matter_z0.csv` and `D_z.csv`, and they must be in the same folder as the notebook. To regenerate them (this runs CAMB), use `python matter_power_Dz.py`.


| HI and thermal noise | Cosmic shear and shape noise | HI × cosmic shear |
|---|---|---|
| ![HI](figures/hi_signal_noise.png) | ![shear](figures/shear_signal_noise.png) | ![cross](figures/cross_spectrum.png) |


| Cumulative SNR | Background quantities |
|---|---|
| ![SNR](figures/cumulative_snr.png) | ![background](figures/background.png) |



**Next step:** Fisher matrix forecast for the dark energy parameters ($w_0$, $w_a$).


## Requirements

The notebook and the scripts in this repository use the following packages / versions:
- Python:       3.12.11
- NumPy:        2.3.2 (version 2.0 or newer is needed, the code uses `np.trapezoid`)
- SciPy:        1.16.1
- Matplotlib:   3.10.5
- CAMB:         1.6.2
- Pandas:       3.0.3
- tabulate and Jupyter (only for the notebook)

These versions can be installed with `pip install -r requirements.txt`, and the notebook also needs `pip install tabulate jupyter`.
