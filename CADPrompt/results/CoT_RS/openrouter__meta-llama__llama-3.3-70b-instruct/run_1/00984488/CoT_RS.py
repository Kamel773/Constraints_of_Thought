
from cadquery import cq

# Draw a sketch of a square with a length and width of 0.86802 units
square = cq.Workplane("XY").rect(0.86802, 0.86802)

# Extrude the square
extruded_square = square.extrude(0.152284)

# Draw a circle with a diameter of 0.86802 units
circle = cq.Workplane("XY").circle(0.86802/2).extrude(0.152284)

# Combine the square and circle sketches
obj = extruded_square.union(circle)

# Save the output as an STL file
obj.val().exportStl("CoT_RS.stl")
   