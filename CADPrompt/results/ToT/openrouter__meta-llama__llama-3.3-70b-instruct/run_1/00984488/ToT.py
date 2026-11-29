from cadquery import cq

# Create a new CADQuery assembly
assembly = cq.Assembly()

# Draw a sketch of a square with a length and width of 0.86802 units
square = cq.Workplane("XY").rect(0.86802, 0.86802)

# Modify the sketch by attaching a semi-circle with a diameter of 0.86802 units to the top of the square
semicircle = square.edges("<>").fillet(0.86802/2).wires().add(cq.Workplane("XY").moveTo(0, 0.86802).circle(0.86802/2).wires())

# Extrude this entire sketch to a height of 0.152284 units to form the 3D object
result = semicircle.extrude(0.152284)

# Save the output with .val().exportStl("ToT.stl")
result.val().exportStl("ToT.stl")