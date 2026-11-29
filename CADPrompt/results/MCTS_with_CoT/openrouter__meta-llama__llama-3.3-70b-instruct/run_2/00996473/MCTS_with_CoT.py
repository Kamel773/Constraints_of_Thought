import cadquery as cq
# Create a rectangle with a length of 1.5 units and a width of 0.40625 units as the base of the object.
result = cq.Workplane('XY').rect(1.5, 0.40625)
# Extrude the rectangular base to a height of 0.023438 units to create the 3D object.
result = result.extrude(0.023438)
# Create three small cylindrical holes in a triangular formation within the rectangle
hole1 = cq.Workplane('XY').circle(0.046875 / 2).extrude(0.023438)
hole2 = cq.Workplane('XY').circle(0.046875 / 2).extrude(0.023438)
hole3 = cq.Workplane('XY').circle(0.046875 / 2).extrude(0.023438)
# Position the holes
hole1 = hole1.translate((0.242188 + 0.039062, 0.203125 - 0.048699, 0))
hole2 = hole2.translate((1.5 - 0.242228 - 0.039062 - 0.046875 / 2 - 0.023438, 0.203125 - 0.048699, 0))
hole3 = hole3.translate((1.5 - 0.242228 - 0.039062 - 0.046875 / 2 + 0.023438, 0.203125 - 0.048699, 0))
# Subtract the holes from the result
result = result - hole1 - hole2 - hole3
# Translate the entire part so that the base of the rectangle aligns with the origin in the Z-axis by moving it up by half the height of the rectangle.
result = result.translate((0, 0, 0.023438 / 2))
# Export the final solid using .val().exportStl("MCTS_with_CoT.stl")
result.val().exportStl("MCTS_with_CoT.stl")