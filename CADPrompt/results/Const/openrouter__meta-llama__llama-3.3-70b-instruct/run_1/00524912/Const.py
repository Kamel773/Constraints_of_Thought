from cadquery import cq

# Define the dimensions of the larger rectangle
length = 0.416808
width = 0.033235
height = 0.75

# Define the dimensions of the smaller rectangle
hinge_length = 0.211685
hinge_width = 0.065736
hinge_height =0.411987

# Define the padding
padding = 0.0065309

# Create the larger rectangle
larger_rectangle = (cq.Workplane("XY")
                     .rect(length, width)
                     .extrude(height))

# Create the smaller rectangle
smaller_rectangle = (cq.Workplane("YZ")
                      .rect(hinge_length, hinge_width)
                      .extrude(hinge_height)
                      .rotate((0, 0, 1), (0, 0, 0), 90)
                      .translate((0, width/2 + padding, 0)))

# Combine the two rectangles
result = larger_rectangle.union(smaller_rectangle)

# Export the result as an STL file
result.val().exportStl("Const.stl")