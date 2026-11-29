import cadquery as cq
# Step 1: Create the main cylinder
main_cylinder = cq.Workplane("XY").circle(1.5 / 2).extrude(0.375)
# Step 2: Cut the centered hole
result = main_cylinder.faces("<Z").workplane(centerOption="CenterOfMass").hole(0.237219)
# Step 3: Export the result
result.val().exportStl("MCTS_with_CoT.stl")