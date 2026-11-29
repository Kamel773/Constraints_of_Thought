import cadquery as cq
# Create a sketch for the inner and outer circles of the pipe on the XZ plane.
inner_circle = (cq.Workplane("XZ")
  .circle(0.35124).extrude(0.75))  # Inner circle extrusion
outer_circle = (cq.Workplane("XZ")
  .circle(0.4125).extrude(0.75))  # Outer circle extrusion
# Combine the inner and outer extrusions using a subtraction operation to create the hollow pipe.
pipe = outer_circle - inner_circle
# Position the pipe so that the flange is at the base and the hollow portion is oriented vertically.
result = pipe
# Export the final solid using.val().exportStl("MCTS_with_CoT.stl").
result.val().exportStl("MCTS_with_CoT.stl")