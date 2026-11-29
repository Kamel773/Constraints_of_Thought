import cadquery as cq

# 1. Sketch a square with sides of 0.25 units on the XY plane, centered at the origin
result = (
    cq.Workplane("XY")
    .center(0, 0)
    .rect(0.25, 0.25)
    .extrude(0.5, both=True)  # Extrude symmetrically to center on origin
)

# Export as STL
result.val().exportStl("MCTS.stl")