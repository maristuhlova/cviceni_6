from circles_stats import has_intersection

circle_a = {"x": 0, "y": 0, "r": 2}
circle_b = {"x": 3, "y": 0, "r": 1}

result = has_intersection(circle_a, circle_b)

if result["intersects"]:
    count = result["intersections_count"]
    print(f"Kružnice se protínají a mají {count} průniky.")
else:
    print("Kružnice se neprotínají.")


