from cadquery import cq

# Draw a rectangular sketch with dimensions 0.5 units by 0.433013 units
rect = cq.Workplane("XY").rect(0.5, 0.433013)

# Cut out four small right-angle triangles from each corner of the rectangle
octagon = rect.fillet(0.05).extrude(0.125)

# Draw two large, regular hexagons, each with a diameter of 0.5 units
hex1 = cq.Workplane("XY").polygon(6, 0.25).center((0, 0.2165065, 0)).extrude(0.75)
hex2 = cq.Workplane("XY").polygon(6, 0.25).center((0,0.2165065, 0)).extrude(0.75)

# Add the octagonal surface and hexagonal columns
result = octagon.union(hex1).union(hex2)

# Save the output as an STL file
result.val().exportStl("ToT.stl")