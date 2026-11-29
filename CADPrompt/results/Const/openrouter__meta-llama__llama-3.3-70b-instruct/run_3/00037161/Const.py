from cadquery import cq

# Create a rectangular base plate with specified dimensions.
result = (cq.Workplane("XY").rect(1.5, 1.5).extrude(0.0255))

# Create a smaller empty rectangle in the center of the square.
small_rect = (cq.Workplane("XY").rect(0.12, 0.24).extrude(0.0255))

# Position the smaller rectangle at the center of the larger square.
small_rect = small_rect.translate((0.5 * (1.5 - 0.12), 0.5 * (1.5 - 0.24), 0))

# Perform a subtractive Boolean operation to create the empty rectangle.
result = result.cut(small_rect)

# Export the result as an STL file.
result.val().exportStl("Const.stl")