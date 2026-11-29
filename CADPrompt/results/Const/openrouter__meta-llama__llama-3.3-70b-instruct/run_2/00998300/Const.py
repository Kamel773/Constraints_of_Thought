from cadquery import cq

# Step 1: Create a sketch of a long vertical rectangle
vertical_rect = cq.Workplane("XY").rect(0.036, 0.0135)

# Step 2: Extrude the vertical rectangle to a specified height
vertical_rect = vertical_rect.extrude(0.9)

# Step 3: Create a sketch of a smaller horizontal rectangle
horizontal_rect = cq.Workplane("XY").rect(0.24, 0.0135)

# Step 4: Position the horizontal rectangle below the top of the vertical rectangle
horizontal_rect = horizontal_rect.translate((0, 0, 0.9 - 0.15))

# Step 5: Extrude the horizontal rectangle to a specified depth
horizontal_rect = horizontal_rect.extrude(0.036)

# Step 6: Combine the vertical and horizontal rectangles into a single object
result = vertical_rect.union(horizontal_rect)

# Export the result as an STL file
result.val().exportStl("Const.stl")