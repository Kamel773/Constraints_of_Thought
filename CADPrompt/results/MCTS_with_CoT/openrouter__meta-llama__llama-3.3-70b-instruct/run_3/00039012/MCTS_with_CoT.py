import cadquery as cq
# Create a sketch for the inner and outer circles of the pipe
inner_circle = cq.Workplane('XY').circle(0.35124).extrude(0.75)
outer_circle = cq.Workplane('XY').circle(0.4125).extrude(0.01125)
# Extrude the outer circle sketch to create the thin flange at the base of the pipe
flange = outer_circle
# Extrude the inner circle sketch to create the hollow pipe
pipe = inner_circle
# Combine the inner and outer extrusions to form the complete pipe structure
result = cq.Workplane('XY').add(pipe).add(flange.cut(pipe))
# Export the final solid using.val().exportStl("MCTS_with_CoT.stl")
result.val().exportStl("MCTS_with_CoT.stl")