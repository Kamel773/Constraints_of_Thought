from cadquery import cq

# Step 1: Create the first rectangular plate for the open book.
plate1 = cq.Workplane("XY").rect(0.46077, 0.75).extrude(0.048077)

# Step 2: Create the second rectangular plate for the open book.
plate2 = cq.Workplane("XY").rect(0.46077, 0.75).extrude(0.048077)

# Step 3: Position the first rectangle to serve as one side of the open book.
plate1 = plate1.translate((0, 0, 0))

# Step 4: Position the second rectangle to form an obtuse angle with the first rectangle, simulating the open book.
plate2 = plate2.translate((0.230385,0, 0)).rotate((0, 1, 0), 30)

# Step 5: Extrude the sketch of the two connected rectangles to create the 3D shape of the open book.
book = plate1.union(plate2)

# Step 6: Apply transformations to ensure the rectangles connect at a single edge, forming the spine of the book.
book = book

# Export the solid object as an STL file
book.val().exportStl("Const.stl")