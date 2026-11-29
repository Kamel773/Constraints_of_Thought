from cadquery import cq

# Create a new CadQuery assembly
result = cq.Assembly()

# Draw a rectangular sketch with dimensions 0.5 units by 0.433013 units
rect = cq.Workplane("XY").rect(0.5, 0.433013)

# Cut out four small right-angle triangles from each corner of the rectangle
octagon = rect.vertices().fillet(0.05).wires().toPending().extrude(0.125)

# Draw two large, regular hexagons, each with a diameter of 0.5 units
hex1 = cq.Workplane("XY").move(0.25, 0.216506).circle(0.25).extrude(0.75, both=True)
hex2 = cq.Workplane("XY").move(-0.25, 0.216506).circle(0.25).extrude(0.75, both=True)

# Combine the octagonal surface and the hexagonal columns
result = result.combine(octagon).combine(hex1).combine(hex2)

# Save the output as an STL file
result.val().exportStl("CoT.stl")