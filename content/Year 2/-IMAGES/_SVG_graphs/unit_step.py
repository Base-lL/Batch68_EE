import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(6, 4))

plt.style.use('dark_background')
fig.patch.set_facecolor('black')
ax.set_facecolor('black')


ax.plot([0, 8], [1, 1], color='white', linewidth=2)
ax.plot([-8, 0], [0, 0], color='white', linewidth=2.5)



ax.set_xlim(-0.5, 4.5)
ax.set_ylim(0, 1.2)

ax.spines['left'].set_position('zero')
ax.spines['bottom'].set_position('zero')
ax.spines['left'].set_color('white')
ax.spines['bottom'].set_color('white')
ax.spines['right'].set_color('none')
ax.spines['top'].set_color('none')




ax.set_xticks([0])
ax.set_yticks([1])
ax.tick_params(axis='y', length=0)
ax.tick_params(axis='x', length=0)


ax.text(2, 1.1, '$u(t)$', fontsize=16)
ax.text(4.0, 0.1, '$t$', fontsize=16, fontstyle='italic', verticalalignment='top')
ax.annotate('', xy=(4.5, 0.06), xytext=(4.2, 0.06), 
            arrowprops=dict(arrowstyle="->", color='white', lw=1.5))


plt.savefig("unit_step.svg", format="svg", transparent=True, bbox_inches="tight")

plt.show()