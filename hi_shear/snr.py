import numpy as np

from .config import f_sky


def snr(C_HI_HI_values, C_gamma_gamma_values, C_HI_gamma_values, HI_noise_values, gamma_noise_values, ell, delta_l):
    D_ell = 2 / ((2 * ell + 1) * delta_l * f_sky)

    cov_HI_HI = D_ell * (C_HI_HI_values + HI_noise_values)**2
    cov_gamma_gamma = D_ell * (C_gamma_gamma_values + gamma_noise_values)**2
    cov_HI_gamma = (D_ell / 2) * (C_HI_gamma_values**2 + (C_HI_HI_values + HI_noise_values) * (C_gamma_gamma_values + gamma_noise_values))
    cov_HI_gamma_gamma_gamma = D_ell * C_HI_gamma_values * (C_gamma_gamma_values + gamma_noise_values)
    cov_HI_HI_HI_gamma = D_ell * (C_HI_HI_values + HI_noise_values) * C_HI_gamma_values
    cov_HI_HI_gamma_gamma = D_ell * C_HI_gamma_values**2

    Cov_matrix = np.array([
        [cov_HI_HI, cov_HI_HI_gamma_gamma, cov_HI_HI_HI_gamma],
        [cov_HI_HI_gamma_gamma, cov_gamma_gamma, cov_HI_gamma_gamma_gamma],
        [cov_HI_HI_HI_gamma, cov_HI_gamma_gamma_gamma, cov_HI_gamma]
    ])

    Cov_matrix_new = np.moveaxis(Cov_matrix, -1, 0)

    Cov_matrix_new_inv = np.linalg.inv(Cov_matrix_new)

    SNR_squared = 0

    for i in range(len(ell)):

        C_vector = np.array([C_HI_HI_values[i], C_gamma_gamma_values[i], C_HI_gamma_values[i]])
        SNR_squared += C_vector.T @ Cov_matrix_new_inv[i] @ C_vector

    SNR = np.sqrt(SNR_squared)
    return SNR
