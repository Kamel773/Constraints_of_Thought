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
parallelogram = cq.Workplane("XY").polyline(parallelogram_pts).close().extrude(height)

# Calculate the centroid of the parallelogram for correct centering
# Average x and y coordinates
cx = sum(p[0] for p in parallelogram_pts) / 4
cy = sum(p[1] for p in parallelogram_pts) / 4

# Square hole dimensions
square_w = 0.306589
square_h = 0.25874

# Create the square hole as a separate solid, positioned to go through the entire height
hole = cq.Workplane("XY").center(cx, cy).rect(square_w, square_h, centered=True).extrude(height * 1.1)

# Subtract the hole from the parallelogram
result = parallelogram.cut(hole)

result.val().exportStl("MCTS_with_Const.stl")
