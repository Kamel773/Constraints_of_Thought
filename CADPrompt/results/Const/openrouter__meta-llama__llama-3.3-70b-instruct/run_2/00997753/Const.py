from cadquery import cq

# Step 1: Create a sketch of a square with rounded corners
result = cq.Workplane("XY").rect(1.5, 1.5).fillet(0.157235).extrude(0.655147)

# Step 2: Create a sketch of an inner square with rounded corners on the top surface
inner_square = cq.Workplane("XY").rect(1.44759, 1.44759).fillet(0.13103).extrude(0.655147)

# Step 3: Negatively extrude the inner square to create a hollow space
result = result.faces('>Z').workplane().place(inner_square).cutBlind(-0.655147)

# Step 4: Translate the object vertically to center it properly
result = result.translate((0, 0, 0.655147 / 2))

# Export the result as an STL file
result.val().exportStl("Const.stl")