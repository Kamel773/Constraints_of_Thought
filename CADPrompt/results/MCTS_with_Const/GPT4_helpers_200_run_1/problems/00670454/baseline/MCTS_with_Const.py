import cadquery as cq
length = 1.125
width = 1.5
height = 0.039474
d_hole = 0.059211
inset_x = 0.108553
inset_y = 0.098684
result = cq.Workplane('XY').rect(length, width).extrude(height)
pass
x_hole = -length / 2 + inset_x
y_hole_top = width / 2 - inset_y
y_hole_bottom = -width / 2 + inset_y
z_hole = height / 2
result = result.faces('>Z').workplane()
result = result.pushPoints([(x_hole, y_hole_top), (x_hole, y_hole_bottom)]).hole(d_hole)
result.val().exportStl('MCTS_with_Const.stl')
