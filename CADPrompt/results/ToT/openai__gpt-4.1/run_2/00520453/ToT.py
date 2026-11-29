import cadquery as cq

# Triangle parameters
base = 0.95149
height = 0.15482
extrude_depth = 0.11183

# Calculate triangle points (center base at origin)
pt1 = (-base/2, 0)
pt2 = (base/2, 0)
pt3 = (0, height)

# Create the 2D triangle and extrude
result = (
    cq.Workplane('XY')
    .polyline([pt1, pt2, pt3, pt1])
    .close()
    .extrude(extrude_depth)
)

# Export as STL
result.val().exportStl("ToT.stl")