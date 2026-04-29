#  (Animation)
# -------------------------
L = 1.0
g_real = 9.8
theta0 = np.radians(20)

fig, ax = plt.subplots(figsize=(5, 5))
ax.set_xlim(-1.2, 1.2)
ax.set_ylim(-1.2, 0.2)
ax.set_aspect('equal')
ax.set_title("Pendulum Animation")
ax.grid(True, alpha=0.3)

line, = ax.plot([], [], color='blue', linewidth=2)
bob, = ax.plot([], [], 'o', color='cyan', markersize=18)


def update(frame):
    t = frame / 20
    theta = theta0 * np.cos(np.sqrt(g_real / L) * t)
    x = L * np.sin(theta)
    y = -L * np.cos(theta)

    line.set_data([0, x], [0, y])
    bob.set_data([x], [y])
    return line, bob


ani = FuncAnimation(fig, update, frames=100, interval=50, blit=True)

plt.close()
HTML(ani.to_jshtml())
