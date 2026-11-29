import cadquery as cq

# Step 1: Create base circle sketch (diameter 0.681818) on XY plane at origin
result = cq.Workplane("XY").circle(0.681818 / 2)

# Step 2: Extrude the base circle by 0.681818 units to form the main cylinder
result = result.extrude(0.681818)

# Step 3: Create a larger circle (diameter 1.5) on top face at Z = 0.681818
result = result.faces("+Z").workplane().circle(1.5 / 2)

# Step 4: Extrude the larger circle by 0.252273 units upward to form the upper segment
result = result.extrude(0.252273)

# Export the final solid
result.val().exportStl("MCTS_with_CoT.stl")