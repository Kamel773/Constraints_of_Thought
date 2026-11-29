from cadquery import cq

# Step 1: Sketch a circle with a diameter of 0.681818 units to create the base of the cylinder.
result = cq.Workplane("XY").circle(0.340909).extrude(0.681818)

# Step 3: Sketch a circle with a diameter of 1.5 units and position it near the top of the existing cylinder.
result = result.faces("<Z").workplane().circle(0.75).extrude(0.252273)

# Save the output as an STL file
result.val().exportStl("MCTS.stl")