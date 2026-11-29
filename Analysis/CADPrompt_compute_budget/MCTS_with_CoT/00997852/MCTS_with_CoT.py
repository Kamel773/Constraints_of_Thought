import cadquery as cq
# Step 1: Create the base rectangle and extrude
base_length = 1.5
base_width = 0.153061
base_height = 0.918367
result = cq.Workplane("XY").box(base_length, base_width, base_height)
# Step 2: On top face, sketch the smaller, centered rectangle
upper_length = 1.43878
upper_width = 0.841837
upper_height = 0.229592
result = result.faces(">Z").workplane(centerOption="CenterOfMass").rect(upper_length, upper_width).extrude(upper_height)
# Export the final solid
result.val().exportStl("MCTS_with_CoT.stl")