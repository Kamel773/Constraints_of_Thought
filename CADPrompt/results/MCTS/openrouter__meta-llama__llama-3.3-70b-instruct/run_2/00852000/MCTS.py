from cadquery import cq

# Step 1: Sketch a square with a length and width of 0.830095 units on the XY plane as the base shape.
result = cq.Workplane("XY").rect(0.830095, 0.830095)

# Step 2: Extrude the square sketch to a height of 0.1703531 units to create the main solid shape.
result = result.extrude(0.1703531)

# Step 3: Cut a smaller square with dimensions 0.676879 units by 0.676879 units and a depth of 0.105467 units from the inside of the extruded square to hollow it out.
result = result.faces("<Z").workplane().rect(0.676879, 0.676879).extrude(-0.105467)

# Step 4: Create a small circle with a diameter of 0.327945 units centered at the bottom of the square and extrude it to a height of 0.105467 units.
result = result.faces("<Z").workplane().circle(0.327945 / 2).extrude(0.105467)

# Create four smaller circles each with a diameter of 0.25606 units and a height of 0.094448 units.
result = result.faces(">Z").workplane().move(0.4150225, 0.4150225).circle(0.25606 / 2).extrude(0.094448)
result = result.faces(">Z").workplane().move(-0.4150225, 0.4150225).circle(0.25606 / 2).extrude(0.094448)
result = result.faces(">Z").workplane().move(-0.4150225, -0.4150225).circle(0.25606 / 2).extrude(0.094448)
result = result.faces(">Z").workplane().move(0.4150225, -0.4150225).circle(0.25606 / 2).extrude(0.094448)

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")