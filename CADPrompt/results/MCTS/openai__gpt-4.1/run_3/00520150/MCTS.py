import cadquery as cq

# Step 1: Sketch the larger square (0.75 x 0.75 units) on the XY plane
l = 0.75
w = 0.75
h = 0.1875
cutout = 0.5625

# Start a workplane at the origin and extrude the main square
main = (
    cq.Workplane("XY")
    .rect(l, w)
    .extrude(h)
)

# Sketch the cutout in the lower-left corner and extrude up
cut = (
    cq.Workplane("XY")
    .rect(cutout, cutout, centered=False)
    .extrude(h)
)

# Subtract the cutout from the main shape
l_shape = main.cut(cut)

# Export as STL
l_shape.val().exportStl("MCTS.stl")