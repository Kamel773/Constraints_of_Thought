from cadquery import cq

# Define the dimensions of the trapezium base
base_length =0.495408
Top_length = 0.148743
height = 0.233091
width =0.744939

# Create the trapezium base
trap_base = (cq.Workplane("XY")
    .moveTo(-base_length/2, -height/2)
    .lineTo(base_length/2, -height/2)
    .lineTo(Top_length/2, height/2)
    .lineTo(-Top_length/2, height/2)
    .close())

# Extrude the trapezium base to form the prism
prism = trap_base.extrude(width)

# Save to STL file
prism.val().exportStl("CoT.stl")