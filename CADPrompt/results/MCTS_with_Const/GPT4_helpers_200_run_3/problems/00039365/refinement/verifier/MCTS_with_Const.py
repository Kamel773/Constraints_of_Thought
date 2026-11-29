import cadquery as cq
parallelogram_pts = [
    (0.6147, 0),
    (1.500795, 0),
    (0.886095, 0.354438),
    (0, 0.354438)
]
height = 0.425326
parallelogram = (
    cq.Workplane("XY")
      .polyline(parallelogram_pts)
      .close()
      .extrude(height)
)
# Compute parallelogram centroid (polygon centroid formula)
def polygon_centroid(pts):
    n = len(pts)
    A = 0
    Cx = 0
    Cy = 0
    for i in range(n):
        xi, yi = pts[i]
        xj, yj = pts[(i+1)%n]
        cross = xi*yj - xj*yi
        A += cross
        Cx += (xi + xj) * cross
        Cy += (yi + yj) * cross
    A *= 0.5
    if abs(A) < 1e-9:
        return (sum([p[0] for p in pts])/n, sum([p[1] for p in pts])/n)
    Cx /= (6*A)
    Cy /= (6*A)
    return (Cx, Cy)
centroid_x, centroid_y = polygon_centroid(parallelogram_pts)
square_w = 0.306589
square_h = 0.25874
# Center square at centroid, on top face, then cut through
result = (
    parallelogram
    .faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .center(centroid_x, centroid_y)
    .rect(square_w, square_h)
    .cutBlind(-height)
)
result.val().exportStl("MCTS_with_Const.stl")
