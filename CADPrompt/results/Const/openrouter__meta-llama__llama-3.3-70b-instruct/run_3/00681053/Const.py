from cadquery import cq

# Step 1: Create the first rectangle for the book cover
rect1 = cq.Workplane("XY").rect(0.46077, 0.75).extrude(0.048077)

# Step 2: Create the second rectangle for the other book cover
rect2 = cq.Workplane("XY").rect(0.46077, 0.75).extrude(0.048077)

# Step 3: Position the second rectangle to form an obtuse angle with the first rectangle
rect2 = rect2.rotate((0, 0, 0), (0, 0, 1), 120)

# Step 4: Extrude the sketch of the connected rectangles to create the book shape
book_shape = rect1.union(rect2)

# Step 5: Apply transformations to position and orient the book correctly
book_shape = book_shape.translate((0, 0, 0)).rotate((0, 0, 0), (0, 0, 1), 0)

# Export the book shape as an STL file
book_shape.val().exportStl("Const.stl")