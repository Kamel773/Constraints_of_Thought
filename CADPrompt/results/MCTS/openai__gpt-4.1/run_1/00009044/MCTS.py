import cadquery as cq

# Step 1: Sketch base circle (diameter 1.5 units)
base = cq.Workplane("XY").circle(1.5 / 2)

# Step 2: Extrude to height 0.375 units
cylinder = base.extrude(0.375)

# Step 3: Sketch and cut center hole (diameter 0.237219 units) on top face
result = (
    cylinder.faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .hole(0.237219)
)

# Export as STL
result.val().exportStl("MCTS.stl")