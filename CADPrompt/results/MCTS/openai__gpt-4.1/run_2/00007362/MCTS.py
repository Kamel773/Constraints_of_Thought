import cadquery as cq

# Step 1: Sketch the rectangle on the XY plane, centered at the origin
length = 0.75
width = 0.06429
height = 0.03929

result = (
    cq.Workplane("XY")
    .rect(length, width, centered=True)
    .extrude(height)
)

# The prism is already centered on the origin due to 'centered=True' in rect.
# Save the result as STL
result.val().exportStl("MCTS.stl")