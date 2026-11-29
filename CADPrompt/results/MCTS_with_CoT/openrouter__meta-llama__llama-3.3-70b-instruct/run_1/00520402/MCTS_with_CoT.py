import cadquery as cq
# Create a long, hollow cylinder with a height of 0.75 units, an outer diameter of 0.078575 units, and an inner diameter of 0.058318 units.
result = (cq.Workplane("XY")
          .circle(0.078575 / 2).extrude(0.75)
          .faces(">Z").shell(-0.058318 / 2))
# Extrude the hollow cylinder along its length to create a three-dimensional shape.
# No additional extrusion is required as the cylinder is already created with the desired height.
# Cut a semi-circular shape with a diameter of 0.078654 units from the middle of the cylinder.
result = (result
          .faces(">Z").hole(0.078654 / 2, 0.75 / 2))
# Export the final solid using.val().exportStl("MCTS_with_CoT.stl")
result.val().exportStl("MCTS_with_CoT.stl")