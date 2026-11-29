# Import the necessary libraries
from cadquery import cq

# Create a new CadQuery object
result = cq.Workplane("XY")

# Sketch an isosceles triangle with the given dimensions
result = result.moveTo(0, 0.075378).lineTo(0.150756, 0).lineTo(0, -0.075378).close().extrude(0.188445)

# Export the 3D object as an STL file
result.val().exportStl("ToT.stl")