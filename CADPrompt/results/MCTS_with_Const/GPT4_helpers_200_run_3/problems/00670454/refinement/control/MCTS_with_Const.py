import cadquery as cq
length = 1.125
width = 1.5
height = 0.039474
hole_dia = 0.059211
inset_x = 0.108553
inset_y = 0.098684
# Create the rectangular base
result = cq.Workplane("XY").rect(length, width).extrude(height)
# Calculate hole positions (left edge, inset from top and bottom)
hole_x = -length / 2 + inset_x
hole_y_top = width / 2 - inset_y
hole_y_bottom = -width / 2 + inset_y
# The holes must go all the way through, so drill from any face
result = result.faces(">Z").workplane().pushPoints([
    (hole_x, hole_y_top),
    (hole_x, hole_y_bottom)
]).hole(hole_dia)
result.val().exportStl("MCTS_with_Const.stl")
