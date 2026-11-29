from cadquery import cq

# Step 1: Create the first rectangular plate for the book.
rectangle1 = cq.Workplane("XY").rect(0.46077, 0.75).extrude(0.048077)

# Step 2: Create the second rectangular plate for the book.
rectangle2 = cq.Workplane("XY").rect(0.46077, 0.75).extrude(0.048077)

# Step 3: Position the second rectangle to form an obtuse angle with the first rectangle.
angled_rectangle2 = rectangle2.rotate((0, 0, 0), (0, 0, 1), 120)

# Step 4: Extrude the sketch of the two connected rectangles to create the 3D shape of the book.
book_shape = rectangle1.union(angled_rectangle2)

# Step 5: Apply transformations to correctly position and orient the rectangles for the open book shape.
final_book_shape = book_shape

# Export the final shape as an STL file.
final_book_shape.val().exportStl("Const.stl")