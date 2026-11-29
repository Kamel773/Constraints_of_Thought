from cadquery import cq

# Step 1: Sketch a circle with a diameter of 0.059646 units to serve as the base of the large cylinder.
result = cq.Workplane("XY").circle(0.059646 / 2).extrude(0.750036)

# Step 3: Sketch a circle with a diameter of 0.029823 units on the bottom face of the large cylinder to serve as the base of the smaller cylinder.
result = result.faces("<Z").workplane().circle(0.029823 / 2).extrude(-3.75018)

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")