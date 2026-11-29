import cadquery as cq

# Define parallelogram points
parallelogram_pts = [
    (0.6147, 0),
    (1.500795, 0),
    (0.886095, 0.354438),
    (0, 0.354438)
]

# Calculate parallelogram bounding box for centering square
xs = [p[0] for p in parallelogram_pts]
ys = [p[1] for p in parallelogram_pts]
min_x, max_x = min(xs), max(xs)
min_y, max_y = min(ys), max(ys)
parallelogram_center_x = (min_x + max_x) / 2
parallelogram_center_y = (min_y + max_y) / 2

# Square dimensions
square_w = 0.306589
square_h = 0.25874

# Calculate square lower-left corner for centering
square_lower_left_x = parallelogram_center_x - square_w/2
square_lower_left_y = parallelogram_center_y - square_h/2

# Step 1: Sketch parallelogram
result = (
    cq.Workplane("XY")
    .polyline(parallelogram_pts)
    .close()
)

# Step 2: Extrude parallelogram
result = result.extrude(0.425326)

# Step 3: Cut centered square hole through the parallelogram
result = (
    result.faces("+Z")
    .workplane(centerOption='CenterOfMass')
    .transformed(offset=(parallelogram_center_x, parallelogram_center_y, 0))
    .rect(square_w, square_h, forConstruction=False)
    .cutBlind(-0.425326)
)

# Export as STL
result.val().exportStl("MCTS.stl")