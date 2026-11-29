from cadquery import cq

# Define the base trapezium dimensions.
base_length = 0.495408
top_length = 0.148743
height = 0.233091
prism_width = 0.744939

# Create a trapezium base centered at the origin.
trapezium = (
    cq.Workplane('XY')
    .moveTo(-base_length/2, height/2)
    .lineTo(-top_length/2, -height/2)
    .lineTo(top_length/2, -height/2)
    .lineTo(base_length/2, height/2)
    .close()
)

# Extrude the trapezium base to form the prism.
prism = trapezium.extrude(prism_width)

# Save the output as an STL file.
prism.val().exportStl("Const.stl")