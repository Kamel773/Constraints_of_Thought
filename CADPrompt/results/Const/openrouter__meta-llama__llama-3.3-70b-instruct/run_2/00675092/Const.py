from cadquery import cq

# Define the base and height of the right triangular prism
base = 0.75
height = 0.75
thickness = 0.03

# Create a right triangular prism with the specified base and height
triangle = cq.Workplane("ZX").lineTo(base, 0).lineTo(0, height).close().extrude(thickness)

# Orient the triangular prism in the ZX plane and translate it to center along the Y-axis
prism = triangle.faces("<Y").workplane().center(0, 0)

# Export the solid object as an STL file
triangle.val().exportStl("Const.stl")