import cadquery as cq

# Step 1: Sketch the base rectangle on the XY plane
base = (
    cq.Workplane("XY")
    .rect(1.5, 0.153061)
    .extrude(0.918367)
)

# Step 2: Sketch the smaller rectangle centered on the top face
upper_tier = (
    base.faces("+Z")
    .workplane(centerOption="CenterOfBoundBox")
    .rect(1.43878, 0.841837)
    .extrude(0.229592)
)

# Export as STL
upper_tier.val().exportStl("MCTS.stl")