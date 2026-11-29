from cadquery import cq

# Step 1: Create a rectangular base plate with specified dimensions.
base_rect = cq.Workplane("XY").rect(0.337772, 0.75).extrude(0.021792)

# Step 2: Calculate the dimensions of the smaller rectangle to be subtracted from the base.
smaller_length = 0.337772 - 2 * 0.01816
smaller_width = 0.75 - 2 * 0.01816
smaller_height = 0.021792

# Step 3: Position the smaller rectangle at the center of the base plate.
smaller_rect = cq.Workplane("XY").rect(smaller_length, smaller_width).extrude(smaller_height).translate((0, 0, 0))

# Step 4: Subtract the smaller rectangle from the base plate to form the U shape.
result = base_rect.cut(smaller_rect)

# Step 5: Extrude the U-shaped sketch by a small amount to create the 3D object.
small_amount = 0.01  # Define a small amount for extrusion
extruded_result = result.faces("<Z").fillet(0.001)

# Export the result as an STL file
extruded_result.val().exportStl("Const.stl")