import cadquery as cq

# Step 1: Sketch a rectangle of given dimensions on the XY plane
length = 0.75
width = 0.06429
height = 0.03929

# The center parameter ensures the rectangle is centered at the origin
result = (
    cq.Workplane("XY")
    .rect(length, width, centered=True)
    .extrude(height, both=False)
)

# The prism is already centered at the origin due to centered rectangle sketch and default extrusion

# Export as STL
result.val().exportStl("MCTS.stl")