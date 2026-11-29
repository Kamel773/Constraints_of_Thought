from cadquery import cq

# Step 1: Create the large cylinder
height = 0.75
radius = 0.470339 / 2
cylinder1 = cq.Workplane("XY").circle(radius).extrude(height)

# Step 2: Calculate dimensions for the second cylinder
cylinder2_height = height / 8
radius = 0.470339 / 4 / 2  # Corrected radius calculation for cylinder2
# radius = 0.152542 / 2
# Using the provided diameter directly for accurate results
radius = 0.152542 / 2

# Step 3: Position the second cylinder
padding = 0.247881
cylinder2 = (cq.Workplane("XY")
               .circle(radius)
               .extrude(cylinder2_height)
               .translate((0, -height/2 + cylinder2_height/2 + padding, 0)))

# Step 4: Calculate dimensions for the third cylinder
cylinder3_height = cylinder2_height * 2
radius = 0.075981 / 2
# Using the provided diameter directly for accurate results
# radius = 0.152542 / 4  # This was the original line, corrected below
radius = 0.075981 / 2  # Corrected radius calculation for cylinder3

# Step 5: Position the third cylinder
cylinder3 = (cq.Workplane("XY")
               .circle(radius)
               .extrude(cylinder3_height)
               .translate((0, -height/2 + cylinder2_height/2 + padding, 0)))

# Step 6: Combine all cylinders into a single object
final_object = cylinder1.union(cylinder2).union(cylinder3)

# Step 7: Rotate the entire assembly
final_object_rotated = final_object.rotate((0,0,0), (0,1,0), -90)

# Export the final object as STL
final_object_rotated.val().exportStl("Const.stl")