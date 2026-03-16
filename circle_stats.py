from math import sqrt

circle_1 = {"x": 5, "y": 3, "r": 5}
circle_2 = {"x": 8, "y": 2, "r": 5}

x1 = circle_1["x"]
y1 = circle_1["y"]
r1 = circle_1["r"]
x2 = circle_2["x"]
y2 = circle_2["y"]
r2 = circle_2["r"]


def radius_sum(r1, r2):
    return r1 + r2

def euclid_distance(x1, y1, x2, y2):
    return sqrt((x1 - x2) ** 2 + (y1 - y2) ** 2)

def has_intersection(circle_1, circle_2):
    if euclid_distance(x1, y1, x2, y2) > radius_sum(r1, r2):
        is_intersection = False
    elif euclid_distance(x1, y1, x2, y2) == radius_sum(r1, r2):
        is_intersection = True
        intersections_count = 1
    else:
        is_intersection = True
        intersections_count = 2
    return {"is_intersection": is_intersection,
            "intersections_count": intersections_count}

if __name__ == "__main__":
    print(radius_sum(r1, r2))
    print(euclid_distance(x1,y1,x2,y2))
    print(has_intersection(circle_1, circle_2))
