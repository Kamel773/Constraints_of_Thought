import cadquery as cq

# Step 1: Create base circle sketch
cylinder = cq.Workplane("XY").circle(1.5 / 2)

# Step 2: Extrude to cylinder height
cylinder = cylinder.extrude(0.375)

# Step 3: Cut small center hole on top face
cylinder = (
    cylinder.faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .hole(0.237219)
)

# Export as STL
cylinder.val().exportStl("MCTS.stl")