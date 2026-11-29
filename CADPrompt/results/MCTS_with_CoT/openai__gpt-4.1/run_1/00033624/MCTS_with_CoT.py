import cadquery as cq
length = 0.21429
width = 0.75
height = 0.21429
hole_dia = 0.05371
hole_pad = 0.048699
wp = cq.Workplane('XY')
rect = wp.rect(length, width)
solid = rect.extrude(height)
hole_offset_x = (length / 2) - hole_pad
hole_y = 0
hole1_center = (-hole_offset_x, hole_y)
hole2_center = (hole_offset_x, hole_y)
result = solid.faces('>Z').workplane().pushPoints([hole1_center, hole2_center]).hole(hole_dia)
result.val().exportStl("MCTS_with_CoT.stl")