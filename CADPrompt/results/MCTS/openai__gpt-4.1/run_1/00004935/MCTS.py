import cadquery as cq

# Step 1: Sketch a circle with diameter 1.5 units on XY plane
base = cq.Workplane("XY").circle(1.5/2)
# Step 2: Extrude the circle to height 0.114796 units (base cylinder)
base = base.extrude(0.114796)

# Step 3: Sketch a circle with diameter 1.17857 units on the top face of the base cylinder
# and extrude it to height 0.306123 units (top cylinder)
top_cylinder = (
    base.faces("+Z")
        .workplane(centerOption="CenterOfMass")
        .circle(1.17857/2)
        .extrude(0.306123)
)

# Export as STL
result = top_cylinder.val()
result.exportStl("MCTS.stl")