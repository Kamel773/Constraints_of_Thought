from cadquery import cq

# Step 1: Sketch a circle with a diameter of 0.332143 units to represent the cross-section of the first half of the pipe.
result = (cq.Workplane("XY")
           .circle(0.1660715).extrude(0.281785)
           )

# Step 3: Sketch a circle with a diameter of 0.728571 units to represent the cross-section of the second half of the pipe at the end of the first half.
result = (result
           .workplane(offset=0.281785)
           .circle(0.3642855).extrude(0.321568)
           )

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")