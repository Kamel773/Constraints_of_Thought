from cadquery import cq

# Create a U-shaped sketch with specified base length and width.
base_length = 0.75
base_width = 0.3
U_shape = cq.Workplane("XY").rect(base_length, base_width).extrude(-base_width/2).edges("<Z").fillet(0.05)

# Fill in the empty space of the U-shape while maintaining base dimensions.
filled_U_shape = U_shape.faces(">Z").wires().toPending().extrude(base_width)

# Close the open part of the U-shape with a wider rectangle.
rectangle_width = base_width + 0.45
closed_U_shape = filled_U_shape.faces("<Z").wires().toPending().rect(rectangle_width, base_width).extrude(base_width/2)

# Extrude the sketch to form a 3D object with specified base height.
base_height = 0.15
extruded_U_shape = closed_U_shape.faces(">Z").wires().toPending().extrude(base_height)

# Add additional elements extending up to the specified total height.
total_height = 0.45
clamping_bracket = extruded_U_shape.faces(">Z").wires().toPending().extrude(total_height - base_height)

# Export the 3D object as an STL file.
result = clamping_bracket.val()
result.exportStl("Const.stl")