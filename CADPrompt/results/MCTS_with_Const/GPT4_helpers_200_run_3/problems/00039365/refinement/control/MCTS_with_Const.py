import cadquery as cq
import numpy as np
# Parallelogram points
parallelogram_pts = [
    (0.6147, 0),
    (1.500795, 0),
    (0.886095, 0.354438),
    (0, 0.354438)
]
height = 0.425326
# Create the base parallelogram and extrude
result = (
    cq.Workplane("XY")
    .polyline(parallelogram_pts)
    .close()
    .extrude(height)
)
# Find parallelogram centroid for square placement
parray = np.array(parallelogram_pts)
# Shoelace formula for centroid
A = 0
Cx = 0
Cy = 0
n = len(parallelogram_pts)
for i in range(n):
    x0, y0 = parallelogram_pts[i]
    x1, y1 = parallelogram_pts[(i+1)%n]
    cross = x0*y1 - x1*y0
    A += cross
    Cx += (x0 + x1) * cross
    Cy += (y0 + y1) * cross
A = A * 0.5
Cx = Cx / (6*A)
Cy = Cy / (6*A)
# Square dimensions
square_w = 0.306589
square_h = 0.25874
# Center square at parallelogram centroid
result = (
    result
    .faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .center(Cx, Cy)
    .rect(square_w, square_h)
    .cutBlind(-height)
)
result.val().exportStl("MCTS_with_Const.stl")
