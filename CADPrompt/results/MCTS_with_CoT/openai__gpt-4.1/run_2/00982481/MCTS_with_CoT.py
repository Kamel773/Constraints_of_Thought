import cadquery as cq

# Step 1: Create the base circle (diameter 0.681818 units)
result = cq.Workplane("XY").circle(0.681818 / 2)

# Step 2: Extrude to form the main cylinder (height 0.681818 units)
result = result.extrude(0.681818)

# Step 3: On the top face, create a larger circle (diameter 1.5 units, aligned)
result = result.faces(">Z").workplane().circle(1.5 / 2)

# Step 4: Extrude the larger circle upwards by 0.252273 units
result = result.extrude(0.252273)

# Step 5: Fillet the edge between the two cylinders
# This edge is at Z = 0.681818 and is the intersection of the two cylinders
# Select the edge at the step and fillet with a reasonable radius (small enough to fit)
fillet_radius = min(0.681818, 1.5) * 0.1
result = result.edges().fillet(fillet_radius)

result.val().exportStl("MCTS_with_CoT.stl")