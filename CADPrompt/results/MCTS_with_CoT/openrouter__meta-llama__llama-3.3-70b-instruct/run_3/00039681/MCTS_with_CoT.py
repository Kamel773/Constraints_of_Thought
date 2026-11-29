import cadquery as cq
# Step 1: Sketch a cross-section representing the pipe with the smaller hole diameter.
smaller_hole_diameter = 0.332143
smaller_pipe = (cq.Workplane("XY")
    .circle(smaller_hole_diameter / 2)
    .extrude(0.242143)
)
# Step 3: Sketch the cross-section for the second half of the pipe with the larger hole diameter at the end of the first half.
larger_hole_diameter = 0.728571
larger_pipe = (cq.Workplane("XY")
    .circle(larger_hole_diameter / 2)
    .extrude(0.321568)
)
# Combine the two halves of the pipe
result = smaller_pipe.union(larger_pipe.translate((0, 0, 0.242143)))
# Export the final solid using .val().exportStl("MCTS_with_CoT.stl")
result.val().exportStl("MCTS_with_CoT.stl")