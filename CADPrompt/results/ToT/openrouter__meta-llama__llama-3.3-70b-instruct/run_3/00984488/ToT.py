from cadquery import cq

cq = cq
# Draw a sketch of a square with a length and width of 0.86802 units
square = cq.Workplane("XY").rect(0.86802, 0.86802)
# Extrude the square to a height of 0.152284 units to form the 3D object
extruded_square = square.extrude(0.152284)
# Attach a semi-circle with a diameter of 0.86802 units to the top of the square
semi_circle = extruded_square.faces("+Z").edges().fillet(0.86802/2)
# Save the output as an STL file
semi_circle.val().exportStl("ToT.stl")