import cadquery as cq
# Create a rectangle with a length of 1.5 units and a width of 0.40625 units as the base of the 3D object.
rect = cq.Workplane('XY').rect(1.5, 0.40625)
# Extrude the rectangle to a height of 0.023438 units to create the 3D object.
solid = rect.extrude(0.023438)
# Create three small cylindrical holes in a triangular formation within the rectangle.
hole1 = cq.Workplane('XY').circle(0.046875 / 2).extrude(0.023438)
hole2 = cq.Workplane('XY').circle(0.046875 / 2).extrude(0.023438)
hole3 = cq.Workplane('XY').circle(0.046875 / 2).extrude(0.023438)
# Position the holes
hole1 = hole1.translate((0.242188 + 0.046875 / 2, 0.203125 - 0.039062 - 0.046875 / 2, 0))
hole2 = hole2.translate((1.5 - 0.242228 - 0.046875 / 2, 0.203125 - 0.039062 - 0.046875 / 2, 0))
hole3 = hole3.translate((0.75, 0.203125 + 0.039062 + 0.046875 / 2, 0))
# Cut the holes from the solid
solid = solid.cut(hole1)
solid = solid.cut(hole2)
solid = solid.cut(hole3)
# Translate the entire part so that the base of the rectangle aligns with the origin in the Z-axis by moving it up by half the height of the rectangle.
solid = solid.translate((0, 0, 0.023438 / 2))
# Export the final solid
solid.val().exportStl("MCTS_with_CoT.stl")