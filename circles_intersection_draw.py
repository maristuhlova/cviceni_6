import matplotlib.pyplot as plt
from circles_intersection import circle_a, circle_b
def draw_data(circle_1, circle_2):
    fig, ax = plt.subplots()
    kruh_1 = plt.Circle((circle_1["x"], circle_1["y"]), circle_1["r"], fill=False, color="blue")
    kruh_2 = plt.Circle((circle_2["x"], circle_2["y"]), circle_2["r"], fill=False, color="red")

    ax.add_patch(kruh_1)
    ax.add_patch(kruh_2)

    ax.set_xlim(-5, 5)
    ax.set_ylim(-5, 5)

    ax.set_aspect("equal")
    plt.show()

draw_data(circle_a, circle_b)