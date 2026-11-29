from cadquery import cq

# Step 1: Create a rectangular base plate with specified dimensions.
length = 1.08869
width = 0.870954
rect = cq.Workplane("XY").rect(length, width)

# Step 2: Round the top edges of the rectangle with a fillet.
fillet_radius = 0.217746
rounded_rect = rect.fillet(fillet_radius)

# Step 3: Extrude the shape to a specified height.
height = 0.108869
extruded_shape = rounded_rect.extrude(height)

# Step 4: Create a small circular cutout with specified diameter.
cutout_diameter = 0.195965
cutout_radius = cutout_diameter / 2
cutout = cq.Workplane("XY").circle(cutout_radius).extrude(height)

# Step 5: Position the circular cutout at a specified offset from the left edge and centered below the top edges.
cutout_offset_from_left = 0.228625
cutout_centered_below_top_edges = True
if cutout_centered_below_top_edges:
    cutout = cutout.translate((cutout_offset_from_left, width / 2, 0))
else:
    cutout = cutout.translate((cutout_offset_from_left, 0, 0))

# Step 6: Perform a Boolean subtraction to incorporate the cutout into the extruded shape.
result = extruded_shape.cut(cutout)

# Export the result as an STL file
result.val().exportStl("Const.stl")