import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# Load CSV data for V_DS = 0.05 V
df = pd.read_csv("q5_vd_0.05.csv")


# Extract gate voltage and drain current (Update column names to match your file)
vg = df["Vg"].values
id_data = df["Id"].values

# 1. Calculate Transconductance (gm) and find peak for V_TH extrapolation
gm = np.gradient(id_data, vg)
idx_max = np.argmax(gm)

gm_max = gm[idx_max]
vg_max = vg[idx_max]
id_max = id_data[idx_max]

# Linear extrapolation for V_TH (x-intercept of tangent line at max gm)
v_th = vg_max - (id_max / gm_max)

# 2. Extract Subthreshold Swing (SS) in mV/dec

log_id = np.log10(id_data)

dlog_dvg = np.gradient(log_id, vg)
ss = (1.0 / np.max(dlog_dvg)) * 1000

# 3. Visualization
fig, (ax_lin, ax_log) = plt.subplots(1, 2, figsize=(12, 5))

# Linear Plot
ax_lin.plot(vg, id_data, "b-", label=r"$V_{DS} = 0.05\text{ V}$")
v_fit = np.linspace(v_th, vg_max + 0.1, 50)
id_fit = gm_max * (v_fit - v_th)
ax_lin.plot(
    v_fit,
    id_fit,
    "r--",
    label=f"Linear Fit ($V_{{TH}} = {v_th:.2f}\\text{{ V}}$)",
)

ax_lin.set_xlabel("Gate Voltage $V_G$ (V)")
ax_lin.set_ylabel("Drain Current $I_D$ (A)")
ax_lin.set_title("Linear Scale")
ax_lin.grid(True)
ax_lin.legend()

# Logarithmic Plot
ax_log.semilogy(vg, np.abs(id_data), "b-", label=r"$V_{DS} = 0.05\text{ V}$")
ax_log.set_xlabel("Gate Voltage $V_G$ (V)")
ax_log.set_ylabel("Drain Current $I_D$ (A)")
ax_log.set_title("Logarithmic Scale")
ax_log.grid(True, which="both")
ax_log.legend()

plt.tight_layout()
plt.show()

print(f"V_TH = {v_th:.3f} V")
print(f"Subthreshold Swing (SS) = {ss:.1f} mV/dec")