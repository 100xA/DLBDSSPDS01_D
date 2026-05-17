from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[2]
CSV_PATH = PROJECT_ROOT / "data" / "data_exercise_six.csv"
OUTPUT_PATH = PROJECT_ROOT / "histogramm_temperaturen.png"


def load_temperatures(csv_path: Path) -> np.ndarray:
    df = pd.read_csv(csv_path, sep=";", header=None, decimal=",", encoding="utf-8-sig")
    series = pd.Series(df.iloc[:, 0])
    numeric_series = pd.Series(pd.to_numeric(series, errors="coerce"))
    clean_series = numeric_series.dropna()
    return clean_series.to_numpy(dtype=float)


def main() -> None:
    temperatures = load_temperatures(CSV_PATH)

    # Anzahl der Beobachtungen n
    n = len(temperatures)

    # x̄ = (1/n) * Summe aller x_i
    mean = float(np.mean(temperatures))

    # s = sqrt((1/n) * Summe (x_i - x̄)^2)
    # Es wird nicht durch n-1 geteilt, weil die empirische Verteilung betrachtet wird.
    std = float(np.sqrt(np.mean((temperatures - mean) ** 2)))

    # gamma_1 = [(1/n) * Summe (x_i - x̄)^3] / s^3
    # Positive Werte bedeuten einen längeren rechten Rand der Verteilung.
    skewness = float(np.mean((temperatures - mean) ** 3) / std**3)

    # gamma_2 = [(1/n) * Summe (x_i - x̄)^4] / s^4 - 3
    # Der Wert 3 wird abgezogen, damit die Normalverteilung den Exzess 0 hat.
    excess = float(np.mean((temperatures - mean) ** 4) / std**4 - 3)

    # Ausgabe der berechneten Kenngrößen
    print(f"n = {n}")
    print(f"Mittelwert = {mean:.5f}")
    print(f"Standardabweichung = {std:.5f}")
    print(f"Schiefe = {skewness:.5f}")
    print(f"Exzess = {excess:.5f}")

    # Histogrammklassen:
    # Von 6,5 °C bis 14,0 °C mit Klassenbreite 0,5 °C.
    bins = np.arange(6.5, 14.5, 0.5).tolist()

    plt.figure(figsize=(10, 6))

    # Histogramm der empirischen Verteilung:
    # Die Höhe der Balken gibt die absolute Häufigkeit in jeder Klasse an.
    plt.hist(temperatures, bins=bins, edgecolor="black")

    # Vertikale Linie für den Mittelwert x̄
    plt.axvline(mean, linestyle="--", linewidth=2, label=f"Mittelwert = {mean:.2f}")

    # Vertikale Linie für x̄ - s
    plt.axvline(
        mean - std,
        linestyle=":",
        linewidth=2,
        label=f"Mittelwert - s = {mean - std:.2f}",
    )

    # Vertikale Linie für x̄ + s
    plt.axvline(
        mean + std,
        linestyle=":",
        linewidth=2,
        label=f"Mittelwert + s = {mean + std:.2f}",
    )

    plt.xlabel("Temperatur in °C")
    plt.ylabel("Häufigkeit")
    plt.title("Histogramm der empirischen Temperaturverteilung")
    plt.legend()
    plt.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    plt.savefig(OUTPUT_PATH, dpi=300)
    plt.show()


if __name__ == "__main__":
    main()
