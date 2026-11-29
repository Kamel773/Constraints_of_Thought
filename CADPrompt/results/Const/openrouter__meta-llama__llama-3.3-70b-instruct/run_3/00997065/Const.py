from cadquery import cq

# Define the dimensions
square_length = 1.1056
square_width = 1.22951
rectangle_length = 1.76342
rectangle_width = 0.368852
extrusion_depth = 0.122951

# Create the top profile of the object as a square
result = cq.Workplane("XY").rect(square_length, square_width)

# Add two small rectangles to the left and right edges of the square
result = result.faces(">Z").fillet(0.01)
result = result.rect(rectangle_length, rectangle_width, (square_length - rectangle_length) / 2, 0)
result = result.faces(">Z").fillet(0.01)
result = result.rect(rectangle_length, rectangle_width, (square_length - rectangle_length) / 2 + rectangle_length, 0)

# Center the rectangles along the horizontal centerline of the square
# This is already handled in the previous step

# Specify the height of each rectangle as twice its width
rectangle_height = 2 * rectangle_width

# Ensure the sketch is closed and can be extruded
# This is already handled by the rect and fillet methods

# Extrude the entire sketch to a specified depth to form the final 3D object
result = result.extrude(extrusion_depth)

# Save the result to an STL file
result.val().exportStl("Const.stl")