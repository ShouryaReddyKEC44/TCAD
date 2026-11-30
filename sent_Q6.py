import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

df = pd.read_csv("q6.csv")

vds = df["Vds"]

plt.figure(figsize=(8, 5))
plt.plot(vds, df["Id_Vg_0.3V"], label=r"$V_G = 0.3\text{ V}$")
plt.plot(vds, df["Id_Vg_0.6V"], label=r"$V_G = 0.6\text{ V}$")
plt.plot(vds, df["Id_Vg_0.9V"], label=r"$V_G = 0.9\text{ V}$")
plt.plot(vds, df["Id_Vg_1.2V"], label=r"$V_G = 1.2\text{ V}$")

I_d_max = df['Id_Vg_1.2V']
gd = np.gradient(I_d_max, vds)
print("Ro = ", (1/np.min(gd))*0.001)

plt.xlabel("Drain Voltage $V_{DS}$ (V)")
plt.ylabel("Drain Current $I_D$ (A)")
plt.title("Output Characteristics ($I_D - V_{DS}$)")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()