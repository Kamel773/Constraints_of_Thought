import cadquery as cq

# Step 1: Define the parallelogram points
parallelogram_pts = [
    (0.6147, 0),
    (1.500795, 0),
    (0.886095, 0.354438),
    (0, 0.354438)
]

# Step 2: Create the parallelogram as a wire and extrude
parallelogram = (
    cq.Workplane("XY")
    .polyline(parallelogram_pts)
    .close()
    .extrude(0.425326)
)

# Step 3: Compute the bounding box of the parallelogram for centering
min_x = min([p[0] for p in parallelogram_pts])
max_x = max([p[0] for p in parallelogram_pts])
min_y = min([p[1] for p in parallelogram_pts])
max_y = max([p[1] for p in parallelogram_pts])

center_x = (min_x + max_x) / 2
center_y = (min_y + max_y) / 2

# Step 4: Define square dimensions
square_w = 0.306589
square_h = 0.25874

# Square lower left corner for centering
square_lowerleft_x = center_x - square_w / 2
square_lowerleft_y = center_y - square_h / 2

# Step 5: Cut the square hole through the parallelogram
result = (
    parallelogram
    .faces('>Z').workplane(centerOption='CenterOfMass')
    .center(center_x, center_y)
    .rect(square_w, square_h)
    .cutBlind(-0.425326)
)

# Step 6: Export to STL
result.val().exportStl("CoT.stl")
