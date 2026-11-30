import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

df1= pd.read_csv("q10_idvg.csv")
df2= pd.read_csv("q10_1_idvg.csv")

vg1 = df1["Vg"]
vg2 = df2["Vg"]

plt.figure(figsize=(8, 5))
plt.plot(vg1, df1["Id"], label=r"$V_G = 5nm\text{ V}$")
plt.plot(vg2, df2["Id"], label=r"$V_G = 8.125nm\text{ V}$")



plt.xlabel("Gate Voltage $V_{DS}$ (V)")
plt.ylabel("Drain Current $I_D$ (A)")
plt.title("Output Characteristics ($I_D - V_{DS}$)")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()