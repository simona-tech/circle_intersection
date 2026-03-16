from circle_stats import has_intersection

circle_1 = {"x": 5, "y": 3, "r": 5}
circle_2 = {"x": 8, "y": 2, "r": 5}

x1 = circle_1["x"]
y1 = circle_1["y"]
r1 = circle_1["r"]
x2 = circle_2["x"]
y2 = circle_2["y"]
r2 = circle_2["r"]

slovnik = has_intersection(circle_1, circle_2)
print(slovnik)

if slovnik["is_intersection"] == True:
    if slovnik["intersections_count"] == 1:
        print("Kružnice mají 1 průsečík.")
    if slovnik["intersections_count"] == 2:
        print("Kružnice mají 2 průsečíky.")
else:
    print("Kružnice nemají průsečík.")


