import cadquery as cq

# Create a circle with a radius of 0.014425 units on the XY plane
result = (
    cq.Workplane("XY")
    .circle(0.014425)
    .extrude(1.5)
)

# Export the cylinder to an STL file
result.val().exportStl("MCTS.stl")