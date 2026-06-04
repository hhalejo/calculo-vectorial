import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

st.set_page_config(page_title="Cálculo Vectorial — Green", layout="wide")

st.title("🧮 Taller de Cálculo Vectorial — Teorema de Green")
st.markdown(
    r"""
    Ajusta el radio $R$ con el slider y observa cómo crece el resultado de Green en tiempo real:

    $$A = \frac{24\pi \cdot R^4}{16} = \frac{3\pi R^4}{2}$$

    El resultado **crece con $R^4$** — duplicar el radio multiplica el área por 16.
    """
)

# ── Slider principal ─────────────────────────────────────────────────────────
R = st.slider(
    label="Radio R",
    min_value=0.5,
    max_value=5.0,
    value=2.0,
    step=0.1,
    help="Cambia el radio del círculo para ver el resultado de Green en tiempo real",
)

# ── Cálculo ──────────────────────────────────────────────────────────────────
green_val    = (24 * np.pi * R**4) / 16   # = 3πR⁴/2
green_r1     = (24 * np.pi * 1.0**4) / 16
green_factor = green_val / green_r1

# ── Métricas ─────────────────────────────────────────────────────────────────
col1, col2, col3 = st.columns(3)
col1.metric("Radio R",              f"{R:.1f}")
col2.metric("Green = 24π·R⁴/16",   f"{green_val:.4f}")
col3.metric("Factor vs R=1",        f"×{green_factor:.1f}",
            delta=f"R⁴ = {R**4:.2f}")

st.divider()

# ── Gráficas lado a lado ─────────────────────────────────────────────────────
fig_col, plot_col = st.columns([1, 1])

# ── Campo vectorial con círculo ───────────────────────────────────────────────
with fig_col:
    st.subheader("Campo vectorial F = (x²−y³, x³+y²)")

    lim   = R + 1.0
    pts   = 18
    x_v   = np.linspace(-lim, lim, pts)
    y_v   = np.linspace(-lim, lim, pts)
    X, Y  = np.meshgrid(x_v, y_v)

    U     = X**2 - Y**3
    V     = X**3 + Y**2
    mag   = np.sqrt(U**2 + V**2)
    mag[mag == 0] = 1

    fig1, ax1 = plt.subplots(figsize=(5, 5))
    qv = ax1.quiver(X, Y, U / mag, V / mag, mag,
                    cmap="plasma", alpha=0.80, scale=22)
    plt.colorbar(qv, ax=ax1, label="|F|")

    theta = np.linspace(0, 2 * np.pi, 400)
    ax1.plot(R * np.cos(theta), R * np.sin(theta),
             color="#00e5ff", linewidth=2.5, label=f"Círculo r = {R}")
    ax1.fill(R * np.cos(theta), R * np.sin(theta),
             color="#00e5ff", alpha=0.08)

    ax1.set_xlim(-lim, lim)
    ax1.set_ylim(-lim, lim)
    ax1.set_aspect("equal")
    ax1.set_xlabel("x");  ax1.set_ylabel("y")
    ax1.set_title(f"R = {R}  →  Green = {green_val:.3f}", fontsize=11)
    ax1.legend(loc="upper right", fontsize=9)
    ax1.set_facecolor("#0e1117")
    fig1.patch.set_facecolor("#0e1117")
    ax1.tick_params(colors="white")
    for spine in ax1.spines.values():
        spine.set_edgecolor("#444")
    ax1.xaxis.label.set_color("white")
    ax1.yaxis.label.set_color("white")
    ax1.title.set_color("white")

    st.pyplot(fig1)

# ── Curva Green(R) con marcador en R actual ───────────────────────────────────
with plot_col:
    st.subheader("Crecimiento de Green con R⁴")

    R_range = np.linspace(0.1, 5.5, 300)
    G_range = (24 * np.pi * R_range**4) / 16

    fig2, ax2 = plt.subplots(figsize=(5, 5))
    ax2.plot(R_range, G_range, color="#e77c3e", linewidth=2.5,
             label=r"$\frac{24\pi R^4}{16}$")
    ax2.axvline(R, color="white", linestyle="--", linewidth=1.2, alpha=0.7)
    ax2.axhline(green_val, color="#5ec4ff", linestyle="--",
                linewidth=1.2, alpha=0.7)
    ax2.scatter([R], [green_val], color="#5ec4ff", zorder=5, s=80,
                label=f"R={R}  →  {green_val:.2f}")

    ax2.set_xlabel("R");  ax2.set_ylabel("Green(R)")
    ax2.set_title(r"Green $= \frac{24\pi R^4}{16}$  (crece con $R^4$)", fontsize=11)
    ax2.legend(fontsize=9)
    ax2.set_facecolor("#0e1117")
    fig2.patch.set_facecolor("#0e1117")
    ax2.tick_params(colors="white")
    for spine in ax2.spines.values():
        spine.set_edgecolor("#444")
    ax2.xaxis.label.set_color("white")
    ax2.yaxis.label.set_color("white")
    ax2.title.set_color("white")

    st.pyplot(fig2)

# ── Tabla de valores ──────────────────────────────────────────────────────────
st.divider()
st.subheader("Tabla — Green para distintos radios")

radios_tabla = [0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 4.0, 5.0]
tabla_data = {
    "Radio R": radios_tabla,
    "R⁴":      [round(r**4, 4) for r in radios_tabla],
    "Green = 24πR⁴/16": [round((24 * np.pi * r**4) / 16, 6) for r in radios_tabla],
}
st.dataframe(tabla_data)

st.caption("CIAF 2026 — Luis Alejandro Ospina | Desplegado en streamlit.io")
