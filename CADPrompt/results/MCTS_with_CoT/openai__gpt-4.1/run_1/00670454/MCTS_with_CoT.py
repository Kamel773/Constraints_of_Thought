import cadquery as cq
length = 1.125
width = 1.5
height = 0.039474
hole_dia = 0.059211
inset_length = 0.108553
inset_width = 0.098684
result = cq.Workplane('XY').rect(length, width).extrude(height)
hole_y_top = (width / 2) - inset_width
hole_y_bottom = -(width / 2) + inset_width
hole_x = -(length / 2) + inset_length
result = result.faces('>Z').workplane()
result = result.pushPoints([(hole_x, hole_y_top), (hole_x, hole_y_bottom)]).hole(hole_dia)
result.val().exportStl("MCTS_with_CoT.stl")