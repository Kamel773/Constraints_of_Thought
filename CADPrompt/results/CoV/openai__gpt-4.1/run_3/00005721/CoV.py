import cadquery as cq

length = 1.5
width = 0.73113
depth = 0.00472

# Define the three points of the triangle
p1 = (-length / 2, -width / 2)
p2 = (length / 2, -width / 2)
p_obtuse = (0, width / 2)

# Create a closed wire by adding close() after polyline
result = (
    cq.Workplane('XY')
    .polyline([p1, p2, p_obtuse])
    .close()
    .extrude(depth, both=True)
)

result.val().exportStl('CoV.stl')