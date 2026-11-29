import cadquery as cq

# Step 1: Draw a circle with a diameter of 1.5 units on the XY plane
result = cq.Workplane("XY").circle(1.5 / 2)

# Step 2: Extrude the sketched circle by 0.113636 units to create a solid cylinder
result = result.extrude(0.113636)

# Step 3: Cut a hole with a diameter of 0.738636 units through the center of the cylinder
result = result.faces("<Z").workplane(centerOption="CenterOfMass").hole(0.738636)

result.val().exportStl("MCTS_with_CoT.stl")