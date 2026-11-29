from cadquery import cq

# Step 1: Create a rectangular base plate with specified dimensions.
rectangle = cq.Workplane("XY").rect(0.647727, 0.051136).extrude(0.025568)

# Step 2: Define the dimensions of the small squares.
square_length = 0.040483
square_width = 0.051136
square_height = 0.008523

# Step 3: Extrude the small squares to 1/3 of the rectangle's height.
square1 = cq.Workplane("XY").rect(square_length, square_width).extrude(square_height)
square2 = cq.Workplane("XY").rect(square_length, square_width).extrude(square_height)

# Step 4: Position the first small square symmetrically on the center of one of the rectangle's shorter edges.
square1 = square1.translate((0.0, 0.5 * (0.647727 - 0.040483), 0.025568 - square_height))

# Step 5: Position the second small square symmetrically on the center of the other rectangle's shorter edge.
square2 = square2.translate((0.0, 0.5 * (0.647727 - 0.040483), 0.025568 - square_height))

# Step 6: Combine the rectangular base plate and the two small squares using Boolean union.
result = rectangle.union(square1).union(square2)

# Export the result as an STL file.
result.val().exportStl("Const.stl")