from cadquery import cq

# Step 1: Create a square base on the X-Z plane with specified dimensions.
result = cq.Workplane("XZ").rect(0.307377, 0.307377)

# Step 2: Extrude the square base along the Y-axis by a specified amount.
result = result.extrude(0.012295)

# Step 3: Sketch a smaller rectangle centered at the same location as the square base.
smaller_rect = cq.Workplane("XZ").rect(0.184426, 0.307377).center(0.307377/2, 0.307377/2)

# Step 4: Extrude the smaller rectangle along the Y-axis to form the main body of the pillar.
smaller_rect_extruded = smaller_rect.extrude(0.737705)

# Combine the two extrusions
result = result.union(smaller_rect_extruded)

# Save the result as an STL file
result.val().exportStl("Const.stl")