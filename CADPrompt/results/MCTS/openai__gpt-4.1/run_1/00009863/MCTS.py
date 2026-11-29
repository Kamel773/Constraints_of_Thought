import cadquery as cq

# Step 1: Sketch a rectangle centered on the XY plane
length = 1.5
width = 0.83721
height = 0.07849

result = (
    cq.Workplane("XY")
    .center(0, 0)
    .rect(length, width)
    .extrude(height)
)

# The base is already centered at the origin in the XY plane

# Export as STL
result.val().exportStl("MCTS.stl")