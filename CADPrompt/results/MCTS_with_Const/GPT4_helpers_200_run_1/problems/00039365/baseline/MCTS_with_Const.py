import cadquery as cq
# Define the parallelogram points
parallelogram_pts = [
    (0.6147, 0),
    (1.500795, 0),
    (0.886095, 0.354438),
    (0, 0.354438)
]
height = 0.425326

# Create the base parallelogram and extrude
result = cq.Workplane("XY").polyline(parallelogram_pts).close().extrude(height)

# Find parallelogram center for square placement
# Use bounding box to compute center
bb = result.val().BoundingBox()
center_x = (bb.xmin + bb.xmax) / 2
center_y = (bb.ymin + bb.ymax) / 2

# Square hole dimensions
square_w = 0.306589
square_h = 0.25874

# Centered square hole on the top face
result = result.faces(">Z").workplane(centerOption="CenterOfMass")\
    .center(center_x, center_y)\
    .rect(square_w, square_h, centered=True)\
    .cutBlind(-height)

result.val().exportStl("MCTS_with_Const.stl")