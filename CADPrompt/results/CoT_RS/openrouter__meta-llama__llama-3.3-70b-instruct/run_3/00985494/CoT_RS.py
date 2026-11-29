from cadquery import cq

# Define the dimensions of the trapezoid base
base_length = 0.495408
base_top_length = 0.148743
base_height = 0.233091
extrude_width = 0.744939

# Create the trapezoid base
trapezoid_base = cq.Workplane("XY").moveTo(-base_length/2, base_height/2).lineTo(base_length/2, base_height/2).lineTo(base_top_length/2, -base_height/2).lineTo(-base_top_length/2, -base_height/2).close()

# Extrude the trapezoid base to form the prism
prism = trapezoid_base.extrude(extrude_width)

# Save to STL file
prism.val().exportStl("CoT_RS.stl")