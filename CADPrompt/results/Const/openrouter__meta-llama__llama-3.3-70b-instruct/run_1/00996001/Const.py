# Import the necessary library
from cadquery import cq

# Define the dimensions
horizontal_section_width = 0.083333
upright_columns_width = 2 * horizontal_section_width
extrusion_height = 0.475
hole_diameter = 0.1375

# Create a U-shaped sketch
U_shaped_sketch = (cq.Sketch()
                      .rect(-upright_columns_width/2, -horizontal_section_width/2, upright_columns_width, horizontal_section_width)
                      .rect(-upright_columns_width/2, horizontal_section_width/2, upright_columns_width, horizontal_section_width))

# Extrude the U-shaped sketch to form the inverted table
inverted_table = (cq.Workplane("XY")
                         .placeSketch(U_shaped_sketch)
                         .extrude(extrusion_height))

# Create a small circular hole at the center of the horizontal surface
hole = (cq.Workplane("XY")
             .circle(hole_diameter/2)
             .extrude(-extrusion_height))  # Extrude through the entire height to create the hole

# Subtract the hole from the inverted table
result = inverted_table.cut(hole)

# Export the result as an STL file
result.val().exportStl("Const.stl")