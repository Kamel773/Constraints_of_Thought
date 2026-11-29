import cadquery as cq
# Create a rectangular prism with the specified dimensions as the base solid.
result = cq.Workplane('XY').box(1.5, 1.02857, 0.17143)
# Create four small holes within the top face of the rectangle, each one positioned close to a different corner.
hole1 = cq.Workplane('XY').circle(0.095635 / 2).extrude(-0.17143)
hole2 = cq.Workplane('XY').circle(0.095635 / 2).extrude(-0.17143)
hole3 = cq.Workplane('XY').circle(0.095635 / 2).extrude(-0.17143)
hole4 = cq.Workplane('XY').circle(0.095635 / 2).extrude(-0.17143)
# Position the holes close to the corners and inset from the edges as specified.
hole1 = hole1.translate((0.263507, 0.219429, 0))
hole2 = hole2.translate((1.5 - 0.263507, 0.219429, 0))
hole3 = hole3.translate((0.263507, 1.02857 - 0.219429, 0))
hole4 = hole4.translate((1.5 - 0.263507, 1.02857 - 0.219429, 0))
# Perform a boolean subtraction operation to remove the volumes of the holes from the rectangular prism.
result = result - hole1 - hole2 - hole3 - hole4
# Export the final solid using .val().exportStl().
result.val().exportStl("MCTS_with_CoT.stl")