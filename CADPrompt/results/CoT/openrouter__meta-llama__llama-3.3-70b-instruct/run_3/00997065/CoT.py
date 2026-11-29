from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane('XY')

# Define the parameters
square_length = 1.1056
square_width = 1.22951
rectangle_length = 1.76342
rectangle_width = 0.368852
rectangle_height = 2 * rectangle_width
extrude_depth = 0.122951

# Create the top profile of the object
profile = (cq.Sketch()
            .rect(square_length, square_width)
            .vertices()
            .fillet(0.1)
             )

# Add two small rectangles to the left and right edges of the square
left_rect = cq.Sketch().rect(rectangle_length, rectangle_width).translate((-square_length/2 - rectangle_length/2, 0))
right_rect = cq.Sketch().rect(rectangle_length, rectangle_width).translate((square_length/2 + rectangle_length/2, 0))

profile = profile.union(left_rect).union(right_rect)

# Extrude the entire sketch to form the final 3D object
result = (result
          .placeSketch(profile)
          .extrude(extrude_depth)
           )

# Save the output as an STL file
result.val().exportStl("CoT.stl")