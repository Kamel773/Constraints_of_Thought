import cadquery as cq
# Create a rectangular base sketch with outer dimensions 0.06 meters by 0.06 meters and inner dimensions 0.052 meters by 0.052 meters
outer_rect = cq.Workplane('XY').rect(0.06, 0.06).extrude(0.75)
inner_rect = cq.Workplane('XY').rect(0.052, 0.052).extrude(0.75)
# Create a new body by subtracting the inner rectangular solid from the outer rectangular solid to form the hollow pipe
result = outer_rect - inner_rect
# Export the final solid using.val().exportStl("MCTS_with_CoT.stl")
result.val().exportStl("MCTS_with_CoT.stl")