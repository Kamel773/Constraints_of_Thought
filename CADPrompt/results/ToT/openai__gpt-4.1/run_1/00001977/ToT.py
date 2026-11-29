import cadquery as cq

# Dimensions
base = 0.20312
height = 0.20312
extrude_height = 0.75

# Points for right triangle (at origin)
p1 = (0, 0)
p2 = (base, 0)
p3 = (0, height)

# Create the triangle and extrude
result = (
    cq.Workplane('XY')
    .polyline([p1, p2, p3, p1])
    .close()
    .extrude(extrude_height)
    .rotate((0, 0, 0), (0, 1, 0), -90)
)

# Export to STL
result.val().exportStl("ToT.stl")