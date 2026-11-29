import cadquery as cq

# Step 1: Sketch a rectangle centered at the origin
length = 0.66788
width = 0.75
height = 0.32847

result = (
    cq.Workplane("XY")
    .center(0, 0)
    .rect(length, width)
    .extrude(height, both=False)
)

# Ensure the object is centered at the origin in all axes
# The extrusion starts from the XY plane (z=0) upward,
# so to center it in Z, shift by -height/2
result = result.translate((0, 0, -height / 2))

# Export to STL
result.val().exportStl("MCTS.stl")