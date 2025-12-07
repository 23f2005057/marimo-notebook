# 23f2005057@ds.study.iitm.ac.in
# This Marimo notebook demonstrates variable dependencies,
# interactive UI widgets, and dynamic markdown rendering.

import marimo

app = marimo.App()


# ------------------ Cell 1 ------------------
@app.cell
def cell1():
    import numpy as np
    import marimo as mo
    
    # Base dataset (documented dependency)
    x = np.linspace(0, 10, 200)
    return x, mo


# ------------------ Cell 2 (Interactive Slider) ------------------
@app.cell
def cell2(mo):
    # Interactive parameter slider
    frequency = mo.ui.slider(1, 10, step=1, value=3, label="Select Wave Frequency")
    frequency
    return frequency


# ------------------ Cell 3 (Dependent Calculation) ------------------
@app.cell
def cell3(x, frequency):
    # y depends on both x and slider value (documenting dependency flow)
    y = np.sin(frequency.value * x)
    return y


# ------------------ Cell 4 (Dynamic Markdown Output) ------------------
@app.cell
def cell4(mo, frequency):
    mo.md(f"""
    ## 📊 Interactive Data Analysis

    You selected **frequency = {frequency.value}**  
    The plot will update automatically based on this value.
    """)
    return


# ------------------ Cell 5 (Plot Visualization) ------------------
@app.cell
def cell5(x, y):
    import matplotlib.pyplot as plt
    
    plt.figure(figsize=(6, 3))
    plt.plot(x, y)
    plt.title("Sine Wave Based on Interactive Frequency")
    plt.xlabel("x")
    plt.ylabel("sin(f × x)")
    plt.grid(True)
    plt.show()
    return


# ------------------ Run Application ------------------
if __name__ == "__main__":
    app.run()
