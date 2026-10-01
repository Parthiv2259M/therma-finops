import unittest
import math
from uri_engine import (
    hardware_depreciation,
    cloud_risk,
    queue_urgency,
    dynamic_weights,
    compute_uri,
    should_offload,
    _sigmoid,
)

K_B = 8.617e-5
T_REF = 318.15
T_CRIT = 358.15


class TestHardwareDepreciation(unittest.TestCase):
    def _call(self, T_j=330.0, delta_T=10.0):
        return hardware_depreciation(
            T_j=T_j, T_ref=T_REF, E_a=0.7, k_b=K_B,
            delta_T=delta_T, n=2.0, C=1e4, L0=50000.0, f_cyc=1.0,
            w1=0.6, w2=0.4, k_D=10.0, D_mid=0.5
        )

    def test_nominal_moderate_temp(self):
        result = self._call(T_j=340.0, delta_T=15.0)
        self.assertGreater(result, 0.0)
        self.assertLess(result, 1.0)

    def test_at_reference_temp(self):
        result = self._call(T_j=T_REF, delta_T=0.0)
        self.assertLess(result, 0.1)

    def test_at_critical_temp(self):
        result = self._call(T_j=T_CRIT, delta_T=40.0)
        self.assertGreater(result, 0.5)

    def test_output_range(self):
        for T_j in [T_REF, 330, 350, T_CRIT, 400, 500]:
            for delta_T in [0, 5, 20, 50]:
                result = self._call(T_j=T_j, delta_T=delta_T)
                self.assertGreaterEqual(result, 0.0)
                self.assertLessEqual(result, 1.0)


class TestCloudRisk(unittest.TestCase):
    def _call(self, P_spot_history=None, p_evict=0.05):
        if P_spot_history is None:
            P_spot_history = [0.04, 0.042, 0.038, 0.041, 0.039]
        result, sigma = cloud_risk(
            P_spot_history=P_spot_history,
            p_evict=p_evict, C_penalty=0.10, C_migrate=0.05,
            L_reexec=0.08, lambda_cost=1.0, P_ref=0.04,
            C_ref=0.25, mu1=0.5, mu2=0.5, k_R=10.0,
            R_mid=0.5, window_W=5
        )
        return result, sigma

    def test_nominal(self):
        result, _ = self._call()
        self.assertGreater(result, 0.0)
        self.assertLess(result, 1.0)

    def test_empty_price_history(self):
        result, sigma = self._call(P_spot_history=[])
        self.assertEqual(sigma, 0.0)
        self.assertGreaterEqual(result, 0.0)

    def test_high_eviction(self):
        low_result, _ = self._call(p_evict=0.05)
        high_result, _ = self._call(p_evict=0.90)
        self.assertGreater(high_result, low_result)


class TestQueueUrgency(unittest.TestCase):
    def _call(self, queue_depth=5, deadline_remaining=60.0, task_complexity=5.0):
        return queue_urgency(
            queue_depth=queue_depth, q_max=10.0,
            deadline_remaining=deadline_remaining,
            task_complexity=task_complexity,
            c_max=10.0, nu1=0.4, nu2=0.35, nu3=0.25, epsilon=1e-3
        )

    def test_nominal(self):
        result = self._call()
        self.assertGreater(result, 0.0)
        self.assertLess(result, 1.0)

    def test_deadline_passed(self):
        result = self._call(deadline_remaining=0.0)
        self.assertGreater(result, 0.5)


class TestDynamicWeights(unittest.TestCase):
    def _call(self, T_j=330.0, sigma_P=0.005):
        return dynamic_weights(
            T_j=T_j, T_crit=T_CRIT, sigma_P=sigma_P,
            sigma_P_bar=0.01, alpha0=0.33, alpha_max=0.70,
            beta0=0.33, beta_max=0.50, p_exp=2.0,
            kappa=2.0, gamma_min=0.10
        )

    def test_simplex_constraint(self):
        for T in [300, 320, 340, T_CRIT, 370]:
            for s in [0.0, 0.005, 0.01, 0.05]:
                alpha, beta, gamma = self._call(T_j=T, sigma_P=s)
                self.assertAlmostEqual(alpha + beta + gamma, 1.0, places=6)

    def test_alpha_escalates_near_tcrit(self):
        alpha_cool, _, _ = self._call(T_j=300.0)
        alpha_hot, _, _ = self._call(T_j=T_CRIT - 1)
        self.assertGreater(alpha_hot, alpha_cool)


class TestComputeURI(unittest.TestCase):
    def test_basic_weighted_sum(self):
        result = compute_uri(0.8, 0.3, 0.5, alpha=0.5, beta=0.3, gamma=0.2)
        expected = 0.5 * 0.8 + 0.3 * 0.3 + 0.2 * 0.5
        self.assertAlmostEqual(result, expected, places=6)

    def test_all_zero(self):
        result = compute_uri(0.0, 0.0, 0.0, 0.33, 0.33, 0.34)
        self.assertAlmostEqual(result, 0.0, places=6)


class TestShouldOffload(unittest.TestCase):
    def test_above_threshold(self):
        self.assertTrue(should_offload(0.6, 0.55))

    def test_at_threshold(self):
        self.assertTrue(should_offload(0.55, 0.55))

    def test_below_threshold(self):
        self.assertFalse(should_offload(0.3, 0.55))


class TestSigmoid(unittest.TestCase):
    def test_midpoint(self):
        self.assertAlmostEqual(_sigmoid(0.5, k=10.0, midpoint=0.5), 0.5, places=6)

    def test_large_positive(self):
        self.assertGreater(_sigmoid(10.0, k=10.0, midpoint=0.5), 0.99)


if __name__ == "__main__":
    unittest.main()
