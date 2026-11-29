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
# Compute parallelogram center on XY (average of vertex positions)
x_coords = [pt[0] for pt in parallelogram_pts]
y_coords = [pt[1] for pt in parallelogram_pts]
center_x = sum(x_coords) / 4
center_y = sum(y_coords) / 4
# Square (rectangular) hole parameters
square_w = 0.306589
square_h = 0.25874
# Cut square hole through the body, centered in parallelogram
result = (
    result
    .faces("+Z")
    .workplane(origin=(center_x, center_y, height))
    .rect(square_w, square_h)
    .cutBlind(-height)
)
result.val().exportStl("MCTS_with_Const.stl")
