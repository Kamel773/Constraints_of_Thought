import cadquery as cq

base = 0.037173
height = 0.759401
thick = 0.015931
wall = 0.01

# Define outer and inner triangles
outer = [
    (0, 0),
    (base, 0),
    (0, height),
]
inner = [
    (wall, wall),
    (base - wall, wall),
    (wall, height - wall),
]

# Create a 2D profile with an inner hole using wire order
result = (
    cq.Workplane('XY')
    .polyline(outer)
    .close()
    .polyline(inner)
    .close()
    .extrude(thick)
)

result.val().exportStl('CTP.stl')