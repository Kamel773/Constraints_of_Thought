from cadquery import cq

# Step 1: Create a rectangular sketch with specified dimensions.
result = cq.Workplane("XY").rect(0.982759, 0.124138).extrude(0.827586)

# Step 2: Cut out two small rectangles from the bottom left and bottom right corners.
small_rect = cq.Workplane("XY").rect(0.444828, 0.124138).extrude(0.827586)
result = result - small_rect.translate((0.0539655, 0, 0))
result = result - small_rect.translate((0.5377935, 0, 0))

# Step 3: Translate the object to center it properly with respect to its width.
result = result.translate((0, 0, 0))

# Step 4: Adjust the object's height by 0.077586 units.
adjusted_height = 0.827586 + 0.077586
result = result.scale((1, 1, adjusted_height / 0.827586))

# Export the final object as an STL file.
result.val().exportStl("Const.stl")