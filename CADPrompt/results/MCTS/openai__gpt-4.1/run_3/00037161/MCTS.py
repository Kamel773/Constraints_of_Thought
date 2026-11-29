import cadquery as cq

# Step 1: Sketch a 1.5 by 1.5 unit square on the XY plane
result = (
    cq.Workplane("XY")
    .rect(1.5, 1.5)
    .extrude(0.0255)
)

# Step 3: Sketch a 0.12 by 0.24 unit rectangle centered on the top face and cut it (to make it empty)
result = (
    result.faces('>Z')
    .workplane(centerOption="CenterOfBoundBox")
    .rect(0.12, 0.24)
    .cutBlind(-0.0255)
)

# Export as STL
result.val().exportStl("MCTS.stl")