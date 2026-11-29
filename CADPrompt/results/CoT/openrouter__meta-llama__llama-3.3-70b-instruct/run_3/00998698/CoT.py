# Import the CadQuery library
from cadquery import cq

# Draw a rectangular sketch with dimensions 0.5 units by 0.433013 units
rect = cq.Workplane("XY").rect(0.5, 0.433013)

# Cut out four small right-angle triangles from each corner of the rectangle
# to create an octagonal surface
octagon = rect.fillet(0.05).extrude(0.125)

# Draw two large, regular hexagons, each with a diameter of 0.5 units,
# placed symmetrically on opposite ends of the octagonal surface
hex1 = cq.Workplane("XY").moveTo(0.25, 0.2165065).polygon(6, 0.25).extrude(0.75)
hex2 = cq.Workplane("XY").moveTo(-0.25, 0.2165065).polygon(6, 0.25).extrude(0.75)

# Combine the octagonal surface and hexagonal columns
result = octagon.union(hex1).union(hex2)

# Save the output as an STL file
result.val().exportStl("CoT.stl")