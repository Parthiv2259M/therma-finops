# uri_engine.py
import math
import statistics


def hardware_depreciation(T_j, T_ref, E_a, k_b, delta_T, n, C, L0, f_cyc,
                          w1, w2, k_D, D_mid):
    try:
        arrhenius_exp = (E_a / k_b) * (1.0 / T_ref - 1.0 / T_j)
        AF = math.exp(arrhenius_exp)
    except OverflowError:
        AF = 1e6

    arrhenius_norm = 1.0 - (1.0 / AF) if AF > 0 else 0.0
    arrhenius_norm = max(0.0, min(1.0, arrhenius_norm))

    if delta_T > 0 and C > 0:
        N_f = C * (delta_T ** (-n))
        cyclic_damage = f_cyc / N_f if N_f > 0 else 1.0
    else:
        cyclic_damage = 0.0
    cyclic_damage = max(0.0, min(1.0, cyclic_damage))

    raw = w1 * arrhenius_norm + w2 * cyclic_damage
    return _sigmoid(raw, k_D, D_mid)


def cloud_risk(P_spot_history, p_evict, C_penalty, C_migrate, L_reexec,
               lambda_cost, P_ref, C_ref, mu1, mu2, k_R, R_mid, window_W):
    if len(P_spot_history) >= 2:
        window = P_spot_history[-window_W:] if len(P_spot_history) >= window_W else P_spot_history
        sigma_P = statistics.stdev(window)
        volatility_norm = sigma_P / P_ref if P_ref > 0 else 0.0
    else:
        sigma_P = 0.0
        volatility_norm = 0.0
    volatility_norm = max(0.0, min(1.0, volatility_norm))

    eviction_cost = p_evict * (C_penalty + C_migrate + L_reexec)
    penalty_norm = (lambda_cost * eviction_cost) / C_ref if C_ref > 0 else 0.0
    penalty_norm = max(0.0, min(1.0, penalty_norm))

    raw = mu1 * volatility_norm + mu2 * penalty_norm
    return _sigmoid(raw, k_R, R_mid), sigma_P


def queue_urgency(queue_depth, q_max, deadline_remaining, task_complexity,
                 c_max, nu1, nu2, nu3, epsilon):
    depth_ratio = queue_depth / q_max if q_max > 0 else 0.0
    if deadline_remaining <= 0:
        deadline_pressure = 1.0
    else:
        deadline_pressure = 1.0 - (deadline_remaining / (deadline_remaining + epsilon))
    complexity_ratio = task_complexity / c_max if c_max > 0 else 0.0
    raw = nu1 * depth_ratio + nu2 * deadline_pressure + nu3 * complexity_ratio
    return max(0.0, min(1.0, raw))


def dynamic_weights(T_j, T_crit, sigma_P, sigma_P_bar, alpha0, alpha_max,
                    beta0, beta_max, p_exp, kappa, gamma_min):
    if T_j >= T_crit:
        alpha = alpha_max
    elif T_crit > T_j:
        thermal_ratio = (T_j - 273.15) / (T_crit - 273.15) if (T_crit - 273.15) > 0 else 0.0
        thermal_ratio = max(0.0, min(1.0, thermal_ratio))
        alpha = alpha0 + (alpha_max - alpha0) * (thermal_ratio ** p_exp)
    else:
        alpha = alpha0

    vol_ratio = sigma_P / sigma_P_bar if sigma_P_bar > 0 else 0.0
    beta = beta0 + (beta_max - beta0) * min(1.0, kappa * vol_ratio)
    beta = min(beta, beta_max)

    gamma = max(gamma_min, 1.0 - alpha - beta)
    total = alpha + beta + gamma
    if total > 0:
        alpha /= total
        beta /= total
        gamma /= total
    return alpha, beta, gamma


def compute_uri(D_hw_hat, R_cloud_hat, Q_edge_hat, alpha, beta, gamma):
    return alpha * D_hw_hat + beta * R_cloud_hat + gamma * Q_edge_hat


def should_offload(uri_value, uri_threshold):
    return uri_value >= uri_threshold


def _sigmoid(x, k, midpoint):
    z = -k * (x - midpoint)
    try:
        return 1.0 / (1.0 + math.exp(z))
    except OverflowError:
        return 0.0 if z > 0 else 1.0
