from cadquery import cq

# Step 1: Create a sketch of a long vertical rectangle
vertical_rect = cq.Workplane("XY").rect(0.036, 0.0135)

# Step 2: Extrude the vertical rectangle to a height of 0.9 meters
vertical_rect = vertical_rect.extrude(0.9)

# Step 3: Create a sketch of a smaller horizontal rectangle
horizontal_rect = cq.Workplane("XY").rect(0.24, 0.0135)

# Step 4: Position the horizontal rectangle 0.15 meters below the top of the vertical rectangle
horizontal_rect = horizontal_rect.translate((0, 0, 0.9 - 0.15))

# Step 5: Extrude the horizontal rectangle by 0.036 meters
horizontal_rect = horizontal_rect.extrude(0.036)

# Step 6: Combine the vertical and horizontal rectangles to form a T-shaped object
result = vertical_rect.union(horizontal_rect)

# Export the result as an STL file
result.val().exportStl("Const.stl")