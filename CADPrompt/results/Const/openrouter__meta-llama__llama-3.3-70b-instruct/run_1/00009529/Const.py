from cadquery import cq

# Define the dimensions of the rectangular base plate
length = 1.5
width = 0.55102
height = 0.08347

# Define the dimensions and extrusion height of the larger square on the right
right_square_side = 0.438776
right_square_height = 0.280162

# Define the dimensions and extrusion height of the smaller square on the left
left_square_side = 0.331633
left_square_height = 0.127551

# Create the rectangular base plate
rectangle = (cq.Workplane("XY")
              .rect(length, width)
              .extrude(height))

# Create the larger square on the right
right_square = (cq.Workplane("XY")
                 .translate((length - right_square_side, 0, 0))
                 .rect(right_square_side, right_square_side)
                 .extrude(right_square_height))

# Create the smaller square on the left
left_square = (cq.Workplane("XY")
                .rect(left_square_side, left_square_side)
                .extrude(left_square_height))

# Combine all elements into a single 3D CAD object
combined_object = rectangle.union(right_square).union(left_square)

# Export the combined object as an STL file
combined_object.val().exportStl("Const.stl")