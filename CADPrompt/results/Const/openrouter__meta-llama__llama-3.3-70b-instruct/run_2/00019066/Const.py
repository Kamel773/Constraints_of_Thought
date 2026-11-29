from cadquery import cq

# Step 1: Create a rectangular base with specified dimensions.
rect_length = 0.345
rect_width = 0.0024
rect = cq.Workplane("XY").rect(rect_length, rect_width)

# Step 2: Extrude the rectangle marginally to create a 3D shape.
height = 0.0075
rect_extruded = rect.extrude(height)

# Step 3: Determine the dimensions of the small rectangular rod.
rod_length = 0.00375
rod_width = 0.75
rod_height = 3 * rect_length

# Step 4: Create the small rectangular rod at one corner of the rectangle.
rod = (cq.Workplane("XY")
       .rect(rod_length, rod_width)
       .extrude(rod_height)
       .translate((0, 0, height)))

# Step 5: Combine the rectangular base and the small rod to form the final 3D object.
result = rect_extruded.union(rod)

# Save the result as an STL file
result.val().exportStl("Const.stl")