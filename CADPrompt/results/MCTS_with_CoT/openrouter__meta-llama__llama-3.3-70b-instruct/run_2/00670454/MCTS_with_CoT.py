import cadquery as cq
# Create a sketch of a rectangle with a length of 1.125 units and a width of 1.5 units.
rect = cq.Workplane("XY").rect(1.125, 1.5)
# Extrude the base sketch to a height of 0.039474 units to create the rectangular solid.
solid = rect.extrude(0.039474)
# Create two circular holes on the left side of the rectangular solid, positioned at the top and bottom edges,
# with specified diameters and offsets from the edges.
hole1 = cq.Workplane("XY").moveTo(0.108553, 1.5 - 0.098684).circle(0.059211 / 2).extrude(-0.039474)
hole2 = cq.Workplane("XY").moveTo(0.108553, 0.098684).circle(0.059211 / 2).extrude(-0.039474)
# Subtract the holes from the solid.
solid = solid.cut(hole1)
solid = solid.cut(hole2)
# Filleting the edges of the rectangular solid to smooth out the corners and remove any sharp edges.
solid = solid.fillet(0.01)
# Export the final solid using .val().exportStl("MCTS_with_CoT.stl").
solid.val().exportStl("MCTS_with_CoT.stl")