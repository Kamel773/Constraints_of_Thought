import cadquery as cq

# Step 1: Sketch a rectangle with given length and width
length = 0.74999
width = 0.73843
height = 0.11078
fillet_radius = 0.038

model = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
    .edges().fillet(fillet_radius)
)

# Export the result as STL
model.val().exportStl("MCTS.stl")