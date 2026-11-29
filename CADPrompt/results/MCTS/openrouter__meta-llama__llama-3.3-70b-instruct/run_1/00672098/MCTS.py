from cadquery import cq

# Create a rectangular base sketch with dimensions 0.337772 units in length, 0.75 units in width, and 0.021792 units in height.
result = cq.Workplane("XY").rect(0.337772, 0.75).extrude(0.021792)

# Subtract a smaller rectangle from the center of the base, leaving a margin of 0.01816 units on the sides and top, to form the U shape.
smaller_rect_length = 0.337772 - 2 * 0.01816
smaller_rect_width = 0.75 - 2 * 0.01816
result = result.faces("+Z").rect(smaller_rect_length, smaller_rect_width).cutThruAll()

# Extrude the U-shaped sketch by a small amount to create the 3D object.
result = result.faces("+Z").fillet(0.001)

# Position the resulting U-shaped object in the desired location and orientation within the CAD workspace.
result = result.translate((0, 0, 0))

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")