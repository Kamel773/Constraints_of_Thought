from cadquery import cq

# Step 1: Create a rectangular base plate with specified dimensions.
rect = cq.Workplane("XY").rect(1.08869, 0.870954)

# Step 2: Extrude the rectangle to create a solid object.
rect_extruded = rect.extrude(0.001)  # Extrude by a small amount to create a solid

# Step 3: Round the top edges of the extruded rectangle with a fillet.
rounded_rect = rect_extruded.fillet(0.217746)

# Step 4: Extrude the rounded rectangle to a specified height.
extuded_shape = rounded_rect.extrude(0.108869 - 0.001)  # Subtract the initial extrusion height

# Step 5: Create a small circular cutout centered below the top edges.
cutout = cq.Workplane("XY").circle(0.195965 / 2).extrude(0.108869)

# Position the cutout at the specified offset from the left edge
# and centered below the top edges.
cutout = cutout.translate((0.228625, 0, -0.0544345))

# Step 6: Incorporate the circular cutout into the extruded shape.
result = extuded_shape.cut(cutout)

# Save the result as an STL file
result.val().exportStl("Const.stl")