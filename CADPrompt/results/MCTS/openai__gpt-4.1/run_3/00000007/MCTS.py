import cadquery as cq

# Sketch a circle of radius 0.75 on the XY plane
result = (
    cq.Workplane("XY")
    .circle(0.75)
    .extrude(0.20923)
)

# Export the resulting solid as an STL file
result.val().exportStl("MCTS.stl")