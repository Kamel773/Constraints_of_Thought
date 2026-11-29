import cadquery as cq

# Sketch a rectangle with a length of 0.42 units and a width of 0.75 units on the XY plane
result = (
    cq.Workplane("XY")
    .rect(0.42, 0.75)
    .extrude(0.015)
)

# Save the resulting solid as an STL file
result.val().exportStl("MCTS.stl")