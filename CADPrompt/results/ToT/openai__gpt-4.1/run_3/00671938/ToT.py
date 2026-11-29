import cadquery as cq

# Parameters
diameter = 0.419231
radius = diameter / 2
height = 0.75

# Circle centers
center1 = (-0.09259, -0.022198)
center2 = (0.082574, 0.01872)

# Make first circle
cyl1 = (
    cq.Workplane('XY')
    .center(center1[0], center1[1])
    .circle(radius)
    .extrude(height)
)

# Make second circle
cyl2 = (
    cq.Workplane('XY')
    .center(center2[0], center2[1])
    .circle(radius)
    .extrude(height)
)

# Combine the two cylinders
result = cyl1.union(cyl2)

# Export as STL
result.val().exportStl("ToT.stl")