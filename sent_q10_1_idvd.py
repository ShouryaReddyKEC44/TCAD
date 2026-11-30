import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

df1= pd.read_csv("id_vd_vg0p9V_L5nm.csv")
df2= pd.read_csv("id_vd_vg0p9V_L8p125nm.csv")

vg1 = df1["Vds_V"]
vg2 = df2["Vds_V"]

plt.figure(figsize=(8, 5))
plt.plot(vg1, df1["Id_A"], label=r"$V_G = 5nm\text{ V}$")
plt.plot(vg2, df2["Id_A"], label=r"$V_G = 8.125nm\text{ V}$")



plt.xlabel("Drain Voltage $V_{DS}$ (V)")
plt.ylabel("Drain Current $I_D$ (A)")
plt.title("Output Characteristics ($I_D - V_{DS}$)")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()