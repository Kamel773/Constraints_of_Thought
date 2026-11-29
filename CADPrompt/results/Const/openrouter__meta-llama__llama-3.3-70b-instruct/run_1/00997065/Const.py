from cadquery import cq

# Define the dimensions
square_length = 1.1056
square_width = 1.22951
rectangle_length = 1.76342
rectangle_width = 0.368852
extrusion_depth = 0.122951

# Create the top profile of the object as a square
square = cq.Workplane("XY").rect(square_length, square_width)

# Add two small rectangles to the left and right edges of the square
rectangle1 = cq.Workplane("XY").rect(rectangle_length, rectangle_width).translate([(square_length / 2 - rectangle_width / 2), 0])
rectangle2 = cq.Workplane("XY").rect(rectangle_length, rectangle_width).translate([(-square_length / 2 + rectangle_width / 2), 0])

# Combine the square and rectangles
profile = square.union(rectangle1).union(rectangle2)

# Ensure the sketch is closed and can be extruded
profile = profile.close()

# Extrude the entire sketch to a specified depth to form the final 3D object
result = profile.extrude(extrusion_depth)

# Save the result as an STL file
result.val().exportStl("Const.stl")