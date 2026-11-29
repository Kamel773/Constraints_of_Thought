import cadquery as cq
# Parallelogram points
parallelogram_pts = [
    (0.6147, 0),
    (1.500795, 0),
    (0.886095, 0.354438),
    (0, 0.354438)
]
height = 0.425326
# Create main parallelogram solid
result = (
    cq.Workplane("XY")
    .polyline(parallelogram_pts)
    .close()
    .extrude(height)
)
# Compute parallelogram center on XY
x_coords = [pt[0] for pt in parallelogram_pts]
y_coords = [pt[1] for pt in parallelogram_pts]
center_x = (max(x_coords) + min(x_coords)) / 2
center_y = (max(y_coords) + min(y_coords)) / 2
# Square (rectangular) hole parameters
square_w = 0.306589
square_h = 0.25874
# Center the hole in the parallelogram
hole_center_x = center_x
hole_center_y = center_y
# Cut square hole through the body
result = (
    result.faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .center(hole_center_x - 0.5 * (max(x_coords) + min(x_coords)), hole_center_y - 0.5 * (max(y_coords) + min(y_coords)))
    .rect(square_w, square_h, forConstruction=False)
    .cutBlind(-height)
)
result.val().exportStl("MCTS_with_Const.stl")