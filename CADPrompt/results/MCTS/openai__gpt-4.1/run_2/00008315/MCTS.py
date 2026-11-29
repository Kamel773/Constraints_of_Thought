import cadquery as cq

# Step 1: Sketch the rectangle on the XY plane, centered at the origin
length = 0.75
width = 0.0075
height = 0.075

result = (
    cq.Workplane("XY")
    .rect(length, width, centered=True)
    .extrude(height)
)

# The prism is already centered at the origin by default when using 'centered=True'

# Export as STL
result.val().exportStl("MCTS.stl")