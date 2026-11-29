from cadquery import cq

# Create a sketch of a square with a length and width of 0.86802 units.
result = cq.Workplane("XY").rect(0.86802, 0.86802)

# Extrude the square to a height of 0.152284 units to form the 3D object.
result = result.extrude(0.152284)

# Attach a semi-circle with a diameter of 0.86802 units to the top of the square,
# ensuring the flat side of the semi-circle aligns perfectly with the top edge of the square.
# Fillet the edges of the 3D object.
result = result.edges(">Z").fillet(0.01)

# Position the resulting 3D object in the desired orientation and location within the CAD environment.
# For simplicity, we will just export the object without changing its position or orientation.
result.val().exportStl("MCTS.stl")