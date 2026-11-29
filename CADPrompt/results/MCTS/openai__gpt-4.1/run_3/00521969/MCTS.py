import cadquery as cq

# Step 1: Sketch a rectangle on the XY plane
length = 0.74999
width = 0.73843
fillet_radius = 0.038
height = 0.11078

result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
    .faces('>Z')
    .edges()
    .fillet(fillet_radius)
)

# Export as STL
result.val().exportStl("MCTS.stl")