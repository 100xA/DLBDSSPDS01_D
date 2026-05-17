from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

# Testparameter des HIV-Selbsttests
sensitivitaet = 0.9984
spezifitaet = 0.9980
falsch_positiv_rate = 1 - spezifitaet

# Prävalenzen Thailand
praevalenz_maenner = 0.013
praevalenz_frauen = 0.007

PROJECT_ROOT = Path(__file__).resolve().parents[2]
OUTPUT_PATH = PROJECT_ROOT / "funktionsgraph_prävalenz.png"


# Bayes-Funktion: Wahrscheinlichkeit einer Infektion nach positivem Selbsttest
def p_infiziert_nach_positivem_selbsttest(p):
    return (sensitivitaet * p) / (sensitivitaet * p + falsch_positiv_rate * (1 - p))


# Wertebereich für die Prävalenz: 0 % bis 5 %
p_werte = np.linspace(0.000001, 0.05, 1000)
y_werte = p_infiziert_nach_positivem_selbsttest(p_werte)

# Beispielwerte für Männer und Frauen in Thailand
wert_maenner = p_infiziert_nach_positivem_selbsttest(praevalenz_maenner)
wert_frauen = p_infiziert_nach_positivem_selbsttest(praevalenz_frauen)


plt.figure(figsize=(9, 5.5))

# Funktionsgraph der Bayes-Wahrscheinlichkeit zeichnen
plt.plot(
    p_werte * 100,
    y_werte * 100,
    label=r"$P(I|S)=\frac{0{,}9984p}{0{,}9984p+0{,}0020(1-p)}$",
)

# Markierte Punkte für die beiden Beispielprävalenzen
plt.scatter(
    [praevalenz_maenner * 100, praevalenz_frauen * 100],
    [wert_maenner * 100, wert_frauen * 100],
    zorder=3,
)

# Beschriftung für den Punkt der Männer
plt.annotate(
    f"Männer: p = 1,3 %, P(I|S) = {wert_maenner * 100:.2f} %",
    xy=(praevalenz_maenner * 100, wert_maenner * 100),
    xytext=(1.6, 82),
    arrowprops=dict(arrowstyle="->"),
)

# Beschriftung für den Punkt der Frauen
plt.annotate(
    f"Frauen: p = 0,7 %, P(I|S) = {wert_frauen * 100:.2f} %",
    xy=(praevalenz_frauen * 100, wert_frauen * 100),
    xytext=(1.2, 68),
    arrowprops=dict(arrowstyle="->"),
)

plt.xlabel("Prävalenz p in %")
plt.ylabel("Wahrscheinlichkeit P(I|S) in %")
plt.title("HIV-Selbsttest: Wahrscheinlichkeit einer Infektion nach positivem Test")
plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig(OUTPUT_PATH, dpi=300)
plt.show()
