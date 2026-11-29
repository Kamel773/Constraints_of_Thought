import cadquery as cq; import numpy as np
# Create the first right trapezoidal prism
trap1 = (cq.Workplane("XY")
           .rect(1.11043/2, 1.0011)
           .extrude(0.625913)
           .faces(">Z")
           .rect(0.55953/2, 1.0011)
           .cutThruAll())
# Create the second right trapezoidal prism
trap2 = (cq.Workplane("XY")
           .rect(1.27908/2, 0.201835)
           .extrude(0.75)
           .faces(">Z")
           .rect(0.619642/2, 0.201835)
           .cutThruAll())
# Translate and rotate the second trapezoidal prism
t2 = trap2.translate((1.11043/2 - 1.27908/2, 0, 0))
# Combine the first and second trapezoidal prisms into a single 3D model
result = trap1.union(t2)
# Export the final solid using .val().exportStl("MCTS_with_CoT.stl")
result.val().exportStl("MCTS_with_CoT.stl")