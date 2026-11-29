import cadquery as cq

# Parameters
height = 0.75
diameter = 0.419231
radius = diameter / 2

# Circle centers (xy-plane)
center1 = (-0.09259, -0.022198)
center2 = (0.082574, 0.01872)

# Start a workplane and sketch two overlapping circles
result = (
    cq.Workplane('XY')
    .moveTo(center1[0], center1[1]).circle(radius)
    .moveTo(center2[0], center2[1]).circle(radius)
    .extrude(height)
)

# Export as STL
result.val().exportStl("CoT_RS.stl")