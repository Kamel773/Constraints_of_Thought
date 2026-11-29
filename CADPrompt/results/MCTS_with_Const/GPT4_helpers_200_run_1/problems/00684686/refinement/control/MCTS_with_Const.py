import cadquery as cq
plate_length = 0.231564
plate_width = 0.028954
plate_height = 0.926255
hole_length = 0.12897
hole_height = 0.479215
hole_offset_from_bottom = 0.005463
result = cq.Workplane('XY').box(plate_length, plate_width, plate_height, centered=(True, True, False))
hole_center_x = 0
hole_center_y = 0
hole_center_z = hole_offset_from_bottom + hole_height / 2
# Move to the bottom face and up to the hole center
result = result.faces('>Z').workplane(origin=(0,0,0), offset=-plate_height + hole_center_z)
result = result.rect(hole_length, hole_height, centered=(True, True)).cutBlind(-plate_width)
result = result.translate((-0.050509, -0.014477, 0.286873))
result.val().exportStl("MCTS_with_Const.stl")