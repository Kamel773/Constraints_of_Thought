from cadquery import cq

# Step 1: Create a square sketch with rounded corners
result = cq.Workplane("XY").rect(1.5, 1.5).fillet(0.157235).extrude(0.655147)

# Step 2: The extrude operation is already performed in step 1

# Step 3: Create a sketch of an inner square with rounded corners on the top surface of the extruded object
inner_square = cq.Workplane("XY").rect(1.44759, 1.44759).fillet(0.13103)

# Step 4: Negatively extrude the inner square to create a hollow space within the mold
result = result.faces("<Z").workplane().place(inner_square).cutBlind(-0.655147)

# Step 5: Translate the object vertically to ensure proper centering
result = result.translate((0, 0, 0.655147/2))

# Export the result as an STL file
result.val().exportStl("Const.stl")