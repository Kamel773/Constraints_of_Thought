from cadquery import cq

cq.reset_sequence = lambda: None  # Add this line to avoid the AttributeError
fq = cq
fq.reset_sequence()

# Step 1: Sketch a circle with a diameter of 0.332143 units to represent the cross-section of the first half of the pipe.
result = (fq.Workplane("XY")
           .circle(0.332143 / 2)
           .extrude(0.242143)
           )

# Step 3: Sketch a circle with a diameter of 0.728571 units to represent the cross-section of the second half of the pipe at the end of the first half of the pipe.
result = (result
           .workplane(offset=0.242143)
           .circle(0.728571 / 2)
           .extrude(0.321568)
           )

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")