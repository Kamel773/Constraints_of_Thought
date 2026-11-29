import cadquery as cq

# Define parallelogram points
parallelogram_pts = [
    (0.6147, 0),
    (1.500795, 0),
    (0.886095, 0.354438),
    (0, 0.354438)
]

# Parallelogram extrude height
parallelogram_height = 0.425326

# Square (rectangle) dimensions
square_w = 0.306589
square_h = 0.25874

# Compute parallelogram centroid for square alignment
# The centroid of a quadrilateral: https://en.wikipedia.org/wiki/Centroid#Of_a_polygon
x0, y0 = parallelogram_pts[0]
x1, y1 = parallelogram_pts[1]
x2, y2 = parallelogram_pts[2]
x3, y3 = parallelogram_pts[3]

polygon = parallelogram_pts + [parallelogram_pts[0]]
A = 0.5 * (x0*y1 + x1*y2 + x2*y3 + x3*y0 - (y0*x1 + y1*x2 + y2*x3 + y3*x0))

if abs(A) < 1e-9:
    raise ValueError('Degenerate parallelogram area.')

cx = (1/(6*A)) * ((x0 + x1)*(x0*y1 - x1*y0) + (x1 + x2)*(x1*y2 - x2*y1) + (x2 + x3)*(x2*y3 - x3*y2) + (x3 + x0)*(x3*y0 - x0*y3))
cy = (1/(6*A)) * ((y0 + y1)*(x0*y1 - x1*y0) + (y1 + y2)*(x1*y2 - x2*y1) + (y2 + y3)*(x2*y3 - x3*y2) + (y3 + y0)*(x3*y0 - x0*y3))

# 1. Sketch the parallelogram
result = (
    cq.Workplane("XY")
    .polyline(parallelogram_pts)
    .close()
    .extrude(parallelogram_height)
)

# 2. Centered square (rectangle) on the top face
# The parallelogram is extruded up, so top face is at z=parallelogram_height.
# Place the rectangle's center at the centroid (cx, cy)
square_center_x = cx
square_center_y = cy

# Select top face (Z-max)
faces = result.faces('>Z')
# Each face of the extruded parallelogram is unique, so '>Z' grabs the top

# Centered rectangle at centroid
result = (
    result.faces('>Z')
    .workplane(centerOption="CenterOfMass")
    .center(square_center_x - (parallelogram_pts[0][0] + parallelogram_pts[1][0] + parallelogram_pts[2][0] + parallelogram_pts[3][0])/4, 
            square_center_y - (parallelogram_pts[0][1] + parallelogram_pts[1][1] + parallelogram_pts[2][1] + parallelogram_pts[3][1])/4)
    .rect(square_w, square_h, centered=True)
    .cutBlind(-parallelogram_height)
)

# Export as STL
result.val().exportStl("MCTS.stl")