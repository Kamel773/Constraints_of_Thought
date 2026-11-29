import cadquery as cq

# Create a square of 1.5 x 1.5 units, centered on the origin, and extrude to 0.75 units
result = (
    cq.Workplane("XY")
    .center(0, 0)
    .rect(1.5, 1.5)
    .extrude(0.75)
)

# Export to STL
result.val().exportStl("MCTS.stl")