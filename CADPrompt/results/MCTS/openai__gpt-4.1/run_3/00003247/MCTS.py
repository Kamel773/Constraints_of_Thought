import cadquery as cq

# Step 1: Sketch the rectangle on the XY plane, centered on the origin
length = 0.3    # along X
width = 0.7     # along Y
height = 0.3    # along Z

result = (
    cq.Workplane("XY")
    .rect(length, width, centered=True)
    .extrude(height)
)

# The prism is already centered at the origin with its base on the XY plane
# Export to STL
result.val().exportStl("MCTS.stl")