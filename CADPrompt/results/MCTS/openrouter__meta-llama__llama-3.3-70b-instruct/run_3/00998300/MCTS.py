from cadquery import cq

# Step 1: Sketch a vertical rectangle with dimensions 0.036 meters in length and 0.0135 meters in width.
vertical_rect = cq.Workplane("XY").rect(0.036, 0.0135)

# Step 2: Extrude the vertical rectangle to a height of 0.9 meters.
vertical_extrude = vertical_rect.extrude(0.9)

# Step 3: Sketch a horizontal rectangle with dimensions 0.24 meters in length and 0.0135 meters in width, positioned 0.15 meters below the top of the vertical rectangle.
horizontal_rect = cq.Workplane("XY").rect(0.24, 0.0135).translate((0, 0, 0.9 - 0.15))

# Step 4: Extrude the horizontal rectangle to a height of 0.036 meters to create the T-shaped object
horizontal_extrude = horizontal_rect.extrude(0.036)

# Combine the two extrusions to create the final T-shaped object
result = vertical_extrude.union(horizontal_extrude)

# Save the output as an STL file
result.val().exportStl("MCTS.stl")