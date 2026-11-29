from cadquery import cq

# Step 1: Create a rectangular base plate with specified dimensions.
rect_length = 0.647727
rect_width = 0.051136
rect_height = 0.025568
rectangle = cq.Workplane("XY").rect(rect_length, rect_width).extrude(rect_height)

# Step 2: Sketch two small squares with dimensions derived from the rectangle.
square_length = rect_length / 16
square_width = rect_width
square_height = rect_height / 3
square1 = cq.Workplane("XY").rect(square_length, square_width).extrude(square_height)
square2 = cq.Workplane("XY").rect(square_length, square_width).extrude(square_height)

# Step 3: Position the squares symmetrically on the rectangle's shorter edges.
square1 = square1.translate((0, rect_width/2, 0))
square2 = square2.translate((0, -rect_width/2, 0))

# Step 4: Extrude the rectangle and squares to their respective heights.
extuded_rectangle = rectangle
extruded_squares = square1.union(square2)

# Step 5: Combine the extruded rectangle and squares into a single object.
final_object = extuded_rectangle.union(extruded_squares)

# Export the final object as an STL file.
final_object.val().exportStl("Const.stl")