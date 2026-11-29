from cadquery import cq

# Step 1: Sketch a circle with the outer diameter of 0.85714 units to serve as the base of the cylinder.
outer_diameter = 0.85714
outer_radius = outer_diameter / 2
result = cq.Workplane("XY").circle(outer_radius).extrude(0.75)

# Step 2: Extrude the circular base sketch to a height of 0.75 units to create the outer cylinder.
# Already done in the previous step

# Step 3: Cut a circular hole with a diameter of 0.535714 units through the entire height of the outer cylinder to create the hollow interior.
inner_diameter = 0.535714
inner_radius = inner_diameter / 2
result = result.faces("<Z").workplane().circle(inner_radius).cutThruAll()

# Save the output with.val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")