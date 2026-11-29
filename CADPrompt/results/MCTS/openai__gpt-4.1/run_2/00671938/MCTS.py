import cadquery as cq

# Parameters
diameter = 0.419231
radius = diameter / 2
height = 0.75
# Centers for the two circles
center1 = (-0.09259, -0.022198)
center2 = (0.082574, 0.01872)

# Create a workplane for the base sketch
result = (
    cq.Workplane("XY")
    .moveTo(center1[0], center1[1])
    .circle(radius)
    .moveTo(center2[0] - center1[0], center2[1] - center1[1])
    .circle(radius)
    .extrude(height)
)

# Export to STL
result.val().exportStl("MCTS.stl")