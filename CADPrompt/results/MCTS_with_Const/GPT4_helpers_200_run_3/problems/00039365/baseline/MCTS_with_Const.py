import cadquery as cq
# Define parallelogram points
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
# Calculate parallelogram center for square placement
# Find parallelogram bounds
xs = [p[0] for p in parallelogram_pts]
ys = [p[1] for p in parallelogram_pts]
xmin, xmax = min(xs), max(xs)
ymin, ymax = min(ys), max(ys)
center_x = (xmin + xmax) / 2
center_y = (ymin + ymax) / 2
# Square dimensions
square_w = 0.306589
square_h = 0.25874
# Center square on top face
square_center_x = center_x
square_center_y = center_y
# Cut the square hole through the solid
result = (
    result.faces("+Z")
      .workplane(centerOption="CenterOfMass")
      .center(square_center_x - (xmax + xmin)/2, square_center_y - (ymax + ymin)/2)
      .rect(square_w, square_h)
      .cutBlind(-height)
)
result.val().exportStl("MCTS_with_Const.stl")