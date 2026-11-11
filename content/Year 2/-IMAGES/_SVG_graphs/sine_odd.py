import matplotlib.pyplot as plt
import numpy as np

# Apply dark theme
plt.style.use('dark_background')

fig, ax = plt.subplots(figsize=(8, 5))
fig.patch.set_facecolor('black')
ax.set_facecolor('black')

# 1. Create a perfectly symmetric x-axis range (from -2π to 2π)
x = np.linspace(-2*np.pi, 2*np.pi, 200)
y = np.sin(x)

# Plot the sine wave
ax.plot(x, y, color='white', linewidth=2)

# 2. Center the axes exactly at (0,0) to show origin symmetry
ax.spines['left'].set_position('zero')
ax.spines['bottom'].set_position('zero')
ax.spines['right'].set_color('none')
ax.spines['top'].set_color('none')

ax.set_xlim(-7, 7)
ax.set_ylim(-1.5, 1.5)

# 3. Highlight a specific x and -x to prove f(-x) = -f(x)
x_val = np.pi / 3  # Roughly 1.047
y_val = np.sin(x_val) # ~0.866

# Draw dashed lines for the positive coordinates (Quadrant 1)
ax.plot([x_val, x_val], [0, y_val], color='cyan', linestyle='--', linewidth=1.5)
ax.plot([0, x_val], [y_val, y_val], color='cyan', linestyle='--', linewidth=1.5)

# Draw dashed lines for the negative coordinates (Quadrant 3)
ax.plot([-x_val, -x_val], [0, -y_val], color='cyan', linestyle='--', linewidth=1.5)
ax.plot([0, -x_val], [-y_val, -y_val], color='cyan', linestyle='--', linewidth=1.5)

# Draw a dotted line through the origin connecting the two points
ax.plot([-x_val, x_val], [-y_val, y_val], color='gray', linestyle=':', linewidth=1.5)

# Place dots at the symmetric coordinates and the origin
ax.plot(x_val, y_val, marker='o', color='cyan')
ax.plot(-x_val, -y_val, marker='o', color='cyan')
ax.plot(0, 0, marker='o', color='gray')

# Label the symmetric points
ax.text(x_val + 0.3, y_val + 0.1, r'$(x, \sin(x))$', color='cyan', fontsize=12)
ax.text(-x_val - 2.8, -y_val - 0.2, r'$(-x, -\sin(x))$', color='cyan', fontsize=12)

# Clean up axes and add axis labels
ax.set_xticks([])
ax.set_yticks([])
ax.text(7.2, -0.1, '$x$', fontsize=14, fontstyle='italic')
ax.text(0.2, 1.5, '$\sin(x)$', fontsize=14)

# Draw arrows at the ends of the axes
ax.annotate('', xy=(7, 0), xytext=(6.5, 0), arrowprops=dict(arrowstyle="->", color='white', lw=1.5))
ax.annotate('', xy=(0, 1.5), xytext=(0, 1.3), arrowprops=dict(arrowstyle="->", color='white', lw=1.5))

plt.savefig("sine_odd.svg", format="svg", transparent=True, bbox_inches="tight")
plt.show()