from cadquery import cq

# Create a sketch of a long vertical rectangle with dimensions 0.036 meters in length and 0.0135 meters in width.
vertical_rect = cq.Workplane("XY").rect(0.036, 0.0135)

# Extrude the vertical rectangle sketch to a height of 0.9 meters.
vertical_extrude = vertical_rect.extrude(0.9)

# Create a sketch of a smaller horizontal rectangle with dimensions 0.24 meters in length and 0.0135 meters in width, positioned 0.15 meters below the top of the vertical rectangle.
horizontal_rect = cq.Workplane("XY").rect(0.24, 0.0135).translate((0, 0, 0.9 - 0.15))

# Extrude the horizontal rectangle sketch by 0.036 meters to create the T-shaped object's crossbar.
horizontal_extrude = horizontal_rect.extrude(0.036)

# Combine the vertical and horizontal extrusions to create the T-shaped object.
result = vertical_extrude.union(horizontal_extrude)

# Save the result as an STL file.
result.val().exportStl("MCTS.stl")