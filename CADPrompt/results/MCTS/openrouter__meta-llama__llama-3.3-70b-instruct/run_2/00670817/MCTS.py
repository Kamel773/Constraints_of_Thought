from cadquery import cq

cq = cq
# Sketch a circle with a diameter of 1.5 units on the X-Y plane to serve as the base of the cylinder.
result = (cq.Workplane("XY")
           .circle(0.75).extrude(0.113636)
           .faces("<Z").hole(0.369318, 0.113636))

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")