import cadquery as cq

# Dimensions
l = 1.49973   # length
w = 0.16071   # width
t = 0.05357   # thickness
hd = 0.080357 # hole diameter
r = w / 2     # radius for circles at vertices

# Create the base rectangle with circles at its four corners and extrude
result = (
    cq.Workplane('XY')
    .center(0, 0)
    .rect(l, w)
    .extrude(t)
)

# Add circles at the rectangle's four corners (vertices)
corner_vertices = [
    (l/2,  w/2),
    (l/2, -w/2),
    (-l/2, w/2),
    (-l/2, -w/2)
]

for x, y in corner_vertices:
    result = result.union(
        cq.Workplane('XY').center(x, y).circle(r).extrude(t)
    )

# Drill two holes through the plate at both ends, using only the top face (which is co-planar)
result = (
    result
    .faces('>Z').workplane()
    .pushPoints([(-l/2, 0), (l/2, 0)])
    .hole(hd)
)

# Export as STL
result.val().exportStl('CTP.stl')