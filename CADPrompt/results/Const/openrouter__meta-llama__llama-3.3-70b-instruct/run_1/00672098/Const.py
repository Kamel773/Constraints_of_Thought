from cadquery import cq

# Step 1: Create a rectangular base plate with specified dimensions.
base_rect = cq.Workplane("XY").rect(0.337772, 0.75).extrude(0.021792)

# Step 2: Calculate the dimensions of the smaller rectangle to be subtracted from the center of the base.
smaller_length = 0.337772 - 2*0.01816
smaller_width = 0.75 - 2*0.01816
smaller_height = 0.021792

# Step 3: Position the smaller rectangle at the center of the base plate.
smaller_rect = cq.Workplane("XY").rect(smaller_length, smaller_width).extrude(smaller_height).translate((0, 0, 0))

# Step 4: Subtract the smaller rectangle from the base plate to form the U shape.
result = base_rect.cut(smaller_rect)

# Since we have already extruded our base and smaller rectangle,
# the U shape is already a 3D object and doesn't need to be extruded again.
# Export the final solid object as an STL file.
result.val().exportStl("Const.stl")