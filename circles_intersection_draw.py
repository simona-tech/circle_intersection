import matplotlib.pyplot as plt

circle_1 = {"x": 0.3, "y": 0.3, "r": 0.2}
circle_2 = {"x": 0.4, "y": 0.4, "r": 0.2}

x1 = circle_1["x"]
y1 = circle_1["y"]
r1 = circle_1["r"]
x2 = circle_2["x"]
y2 = circle_2["y"]
r2 = circle_2["r"]

def draw_data(circle_1, circle_2):
    fig, ax = plt.subplots()

    circle1 = plt.Circle((x1, y1), r1, fill=False, color="purple")
    ax.add_patch(circle1)
    circle2 = plt.Circle((x2, y2), r2, fill=False, color="pink")
    ax.add_patch(circle2)

    ax.set_aspect("equal")
    plt.show()

draw_data(circle_1, circle_2)


