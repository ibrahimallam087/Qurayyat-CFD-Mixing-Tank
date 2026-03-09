import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# ==========================
# Global Plot Style
# ==========================
plt.rcParams.update({
    "font.family": "Times New Roman",
    "font.size": 14,
    "axes.labelsize": 16,
    "axes.titlesize": 18,
    "legend.fontsize": 14,
    "xtick.labelsize": 13,
    "ytick.labelsize": 13
})

# ==========================
# Read Excel File
# ==========================
file_path = "mesh_convergence.xlsx"  # change if needed
df = pd.read_excel(file_path)

# ==========================
# Extract Data
# ==========================
cells = df.iloc[0,1:].values

R1 = df.iloc[1,1:].values
R5 = df.iloc[2,1:].values
R8 = df.iloc[3,1:].values

# ==========================
# Plot 1 : Velocity Convergence
# ==========================
fig1, ax1 = plt.subplots(figsize=(8,6))

ax1.plot(cells, R1, marker='o', linewidth=2.5, markersize=7, label='Flux Plane R1')
ax1.plot(cells, R5, marker='s', linewidth=2.5, markersize=7, label='Flux Plane R5')
ax1.plot(cells, R8, marker='^', linewidth=2.5, markersize=7, label='Flux Plane R8')

ax1.set_xlabel('Number of Cells')
ax1.set_ylabel('Average Velocity (m/s)')
ax1.set_title('Mesh Convergence Study')

ax1.grid(True, linestyle='--', alpha=0.6)
ax1.legend(frameon=True)

ax1.ticklabel_format(style='plain', axis='x')

plt.tight_layout()

# Save high quality
fig1.savefig("mesh_convergence_velocity.png", dpi=600, bbox_inches='tight')
fig1.savefig("mesh_convergence_velocity.pdf", bbox_inches='tight')

plt.close(fig1)

# ==========================
# Compute Relative Errors
# ==========================
def relative_error(data):
    errors = []
    for i in range(len(data)-1):
        err = abs(data[i+1] - data[i]) / data[i+1] * 100
        errors.append(err)
    return np.array(errors)

err_R1 = relative_error(R1)
err_R5 = relative_error(R5)
err_R8 = relative_error(R8)

cells_err = cells[1:]

# ==========================
# Plot 2 : Mesh Error
# ==========================
fig2, ax2 = plt.subplots(figsize=(8,6))

ax2.plot(cells_err, err_R1, marker='o', linewidth=2.5, markersize=7, label='R1 Error')
ax2.plot(cells_err, err_R5, marker='s', linewidth=2.5, markersize=7, label='R5 Error')
ax2.plot(cells_err, err_R8, marker='^', linewidth=2.5, markersize=7, label='R8 Error')

ax2.set_xlabel('Number of Cells')
ax2.set_ylabel('Relative Error (%)')
ax2.set_title('Mesh Convergence Error')

ax2.grid(True, linestyle='--', alpha=0.6)
ax2.legend(frameon=True)

ax2.ticklabel_format(style='plain', axis='x')

plt.tight_layout()

# Save high quality
fig2.savefig("mesh_convergence_error.png", dpi=600, bbox_inches='tight')
fig2.savefig("mesh_convergence_error.pdf", bbox_inches='tight')

plt.close(fig2)