import cadquery as cq
base_length = 1.0
base_width = 0.1
base_height = 1.25
extrude_amount = 0.05
total_height = base_height + extrude_amount
wp = cq.Workplane('XY')
prism = wp.box(base_length, base_width, base_height + extrude_amount)
hole_length = 0.5
hole_width = base_width
hole_height = 0.075
hole_bottom_padding = 0.25
hole_bottom_z = -total_height/2 + hole_bottom_padding
hole_center_z = hole_bottom_z + hole_height/2
prism = prism.faces('>Y').workplane(origin=(0,0,hole_center_z)).rect(hole_length, hole_width).cutBlind(-hole_height)
result = prism.translate((0.5, 0, total_height/2))
result.val().exportStl("MCTS_with_Const.stl")