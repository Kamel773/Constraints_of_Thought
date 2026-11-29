import cadquery as cq

side = 0.86802
height = 0.152284
diam = side
radius = diam / 2

# Start the profile at bottom left
profile = (
    cq.Workplane("XY")
    .moveTo(-radius, -side/2)
    .lineTo(-radius, side/2)
    .threePointArc((0, side/2 + radius), (radius, side/2))
    .lineTo(radius, -side/2)
    .close()
)

result = profile.extrude(height)
result.val().exportStl("MCTS_with_CoT.stl")