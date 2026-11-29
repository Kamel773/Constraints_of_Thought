from cadquery import cq

# Define the points of the obtuse scalene triangle
p1 = (0.75, 0)
p2 = (-0.75, 0)
p3 = (0, 0.5 * 0.73113)

# Create a new CadQuery part
triangle = (
    cq.Workplane('XY')
    .moveTo(*p1)
    .lineTo(*p2)
    .lineTo(*p3)
    .lineTo(*p1)
    .close()
    .extrude(0.00472)
)

# Save the result
triangle.val().exportStl('CoT_RS.stl')