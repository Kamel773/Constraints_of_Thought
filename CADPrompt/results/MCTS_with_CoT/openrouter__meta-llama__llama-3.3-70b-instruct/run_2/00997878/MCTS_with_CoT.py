import cadquery as cq
# Create a rectangle with a length of 0.448905 units and a width of 0.75 units as the base sketch.
result = cq.Workplane('XY').rect(0.448905, 0.75).extrude(0.136861)
# Create two symmetrical rectangular holes within the rectangle with rounded corners and specified dimensions
hole1 = cq.Workplane('XY').rect(0.328467, 0.229927).fillet(0.01).center(0.112, 0.104015).extrude(0.136861)
hole2 = cq.Workplane('XY').rect(0.328467, 0.229927).fillet(0.01).center(0.112, -0.104015).extrude(0.136861)
holes = hole1.union(hole2)
# Subtract the holes from the base sketch
result = result - holes
# Export the final solid using.val().exportStl("MCTS_with_CoT.stl")
result.val().exportStl("MCTS_with_CoT.stl")