import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation

INITIAL_POSITION_X = 0
INITIAL_POSITION_Y = 0

VELOCITY_X = 10
VELOCITY_Y = 5

DELTA_TIME = 0.05
NUMBER_OF_ITERATIONS = 10

TOTAL_TIME = NUMBER_OF_ITERATIONS * NUMBER_OF_ITERATIONS



position_x = [INITIAL_POSITION_X]
position_y = [INITIAL_POSITION_Y]




"""
d = vt

xi+1 - xi = v*dt

xi+1 = xi + v*dt
"""


for i in range(0, NUMBER_OF_ITERATIONS):
    new_position_x = position_x[i] + VELOCITY_X * DELTA_TIME
    position_x.append(new_position_x)

    new_position_y = position_y[i] + VELOCITY_Y * DELTA_TIME
    position_y.append(new_position_y)


# print(TOTAL_TIME)
# print(position_x)
# print(position_y)

# plt.scatter(position_x, position_y)
# plt.grid()
# plt.xlabel("X Position")
# plt.ylabel("Y Position")
# plt.show()

fig, ax = plt.subplots()

ax.set_xlim(-1, 8)
ax.set_ylim(-1, 8)

scat_plot = ax.scatter(INITIAL_POSITION_X, INITIAL_POSITION_Y)

def update(frame):
    scat_plot.set_offsets((position_x[frame], position_y[frame]))
    return (scat_plot, )


animation = animation.FuncAnimation(
    fig=fig,
    func=update,
    frames=NUMBER_OF_ITERATIONS,
    interval=100
)

plt.show()