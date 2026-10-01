# uri_config.py
import os
from dotenv import load_dotenv

load_dotenv()

TRIGGER_MODE = os.getenv("TRIGGER_MODE", "uri")
URI_THRESHOLD = float(os.getenv("URI_THRESHOLD", 0.55))

E_A = float(os.getenv("E_A", 0.7))
K_B = 8.617e-5
T_REF = float(os.getenv("T_REF", 318.15))
T_CRIT = float(os.getenv("T_CRIT", 358.15))
COFFIN_MANSON_N = float(os.getenv("COFFIN_MANSON_N", 2.0))
COFFIN_MANSON_C = float(os.getenv("COFFIN_MANSON_C", 1e4))
L0 = float(os.getenv("L0", 50000.0))
F_CYC = float(os.getenv("F_CYC", 1.0))
W1 = float(os.getenv("W1", 0.6))
W2 = float(os.getenv("W2", 0.4))
K_D = float(os.getenv("K_D", 10.0))
D_MID = float(os.getenv("D_MID", 0.5))

MU1 = float(os.getenv("MU1", 0.5))
MU2 = float(os.getenv("MU2", 0.5))
K_R = float(os.getenv("K_R", 10.0))
R_MID = float(os.getenv("R_MID", 0.5))
C_PENALTY = float(os.getenv("C_PENALTY", 0.10))
C_MIGRATE = float(os.getenv("C_MIGRATE", 0.05))
L_REEXEC = float(os.getenv("L_REEXEC", 0.08))
LAMBDA_COST = float(os.getenv("LAMBDA_COST", 1.0))
P_REF = float(os.getenv("P_REF", 0.04))
C_REF = float(os.getenv("C_REF", 0.25))
WINDOW_W = int(os.getenv("WINDOW_W", 5))

NU1 = float(os.getenv("NU1", 0.4))
NU2 = float(os.getenv("NU2", 0.35))
NU3 = float(os.getenv("NU3", 0.25))
Q_MAX = float(os.getenv("Q_MAX", 10.0))
C_MAX = float(os.getenv("C_MAX", 10.0))
EPSILON = float(os.getenv("EPSILON", 1e-3))

ALPHA0 = float(os.getenv("ALPHA0", 0.33))
ALPHA_MAX = float(os.getenv("ALPHA_MAX", 0.70))
BETA0 = float(os.getenv("BETA0", 0.33))
BETA_MAX = float(os.getenv("BETA_MAX", 0.50))
P_EXP = float(os.getenv("P_EXP", 2.0))
KAPPA = float(os.getenv("KAPPA", 2.0))
GAMMA_MIN = float(os.getenv("GAMMA_MIN", 0.10))
SIGMA_P_BAR = float(os.getenv("SIGMA_P_BAR", 0.01))
