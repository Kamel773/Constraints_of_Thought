import cadquery as cq

# Parameters
side = 0.02812
height = 0.75

# Create a square sketch, centered on XY
result = (
    cq.Workplane("XY")
    .center(0, 0)
    .rect(side, side)
    .extrude(height, both=True)
)

# Export as STL
result.val().exportStl("MCTS.stl")