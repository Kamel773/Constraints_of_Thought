from cadquery import cq

# Create a U-shaped sketch with a base length of 0.75 units and a width of 0.3 units
U_shape = (cq.Workplane("XY")
              .rect(0.75, 0.3)
              .extrude(-0.3)
              .edges("<Z").fillet(0.05))

# Fill in the empty space of the U-shape, ensuring the walls of the U are aligned with the base dimensions
U_shape = U_shape.faces(">Z").wires().toPending().extrude(0.3)

# Close the open part of the U-shape with a rectangle that is wider than the U's width by 0.45 units
U_shape = U_shape.faces(">Z").wires().toPending().rect(0.75, 0.3 + 0.45).extrude(0.15)

# Extrude this sketch to form a 3D object with a height of 0.15 units for the base and additional elements extending up to 0.45 units
U_shape = U_shape.faces(">Z").wires().toPending().extrude(0.45 - 0.15)

# Save the output with.val().exportStl("CoT.stl")
result = U_shape.val().exportStl("CoT.stl")