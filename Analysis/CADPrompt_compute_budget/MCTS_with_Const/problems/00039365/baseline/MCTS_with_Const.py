import cadquery as cq
# Define parallelogram points
parallelogram_pts = [
    (0.6147, 0),
    (1.500795, 0),
    (0.886095, 0.354438),
    (0, 0.354438)
]
height = 0.425326
# Create base parallelogram and extrude
result = (
    cq.Workplane('XY')
    .polyline(parallelogram_pts)
    .close()
    .extrude(height)
)
# Compute parallelogram center
x_coords = [pt[0] for pt in parallelogram_pts]
y_coords = [pt[1] for pt in parallelogram_pts]
xmin, xmax = min(x_coords), max(x_coords)
ymin, ymax = min(y_coords), max(y_coords)
x_center = (xmin + xmax) / 2
y_center = (ymin + ymax) / 2
# Square dimensions
sq_w = 0.306589
sq_h = 0.25874
# Center position for the square
sq_x = x_center - sq_w/2
sq_y = y_center - sq_h/2
# Cut square hole through the solid, centrally aligned
result = (
    result.faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .center(x_center, y_center)
    .rect(sq_w, sq_h, centered=True)
    .cutBlind(-height)
)
result.val().exportStl("MCTS_with_Const.stl")