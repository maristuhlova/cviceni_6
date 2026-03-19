import math

def radius_sum(r1, r2):
    return r1 + r2
def euclid_distance(x1, y1, x2, y2):
    return math.sqrt((x1 - x2) ** 2 + (y1 - y2) ** 2)
def has_intersection(kruznice_1, kruznice_2):
    x1, y1, r1 = kruznice_1["x"], kruznice_1["y"], kruznice_1["r"]
    x2, y2, r2 = kruznice_2["x"], kruznice_2["y"], kruznice_2["r"]

    vzdalenost_stredu = euclid_distance(x1, y1, x2, y2)
    soucet_polomeru = radius_sum(r1, r2)
    rozdil_polomeru = (r1 - r2)

    vysledek = {"intersects": False, "intersections_count": 0 }

    if math.isclose(vzdalenost_stredu, soucet_polomeru) and math.isclose(vzdalenost_stredu, rozdil_polomeru):
        vysledek["intersects"] = True
        vysledek["intersections_count"] = 1
    elif rozdil_polomeru < vzdalenost_stredu < soucet_polomeru:
        vysledek["intersects"] = True
        vysledek["intersections_count"] = 1
    return vysledek


