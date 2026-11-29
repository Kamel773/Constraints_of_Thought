import cadquery as cq
length = 1.125
width = 1.5
height = 0.039474
hole_dia = 0.059211
inset_length = 0.108553
inset_width = 0.098684
base = cq.Workplane("XY").rect(length, width).extrude(height)
hole_x = -length / 2 + inset_length
hole_y_top = width / 2 - inset_width
hole_y_bottom = -width / 2 + inset_width
hole_positions = [(hole_x, hole_y_top), (hole_x, hole_y_bottom)]
result = base.faces("<Z").workplane(origin=(0,0,0)).pushPoints(hole_positions).hole(hole_dia)
result.val().exportStl("MCTS_with_Const.stl")
