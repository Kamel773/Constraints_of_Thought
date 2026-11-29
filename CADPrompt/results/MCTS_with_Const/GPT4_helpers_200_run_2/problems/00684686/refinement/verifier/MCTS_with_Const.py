import cadquery as cq
plate_length = 0.231564
plate_width = 0.028954
plate_height = 0.926255
hole_length = 0.12897
hole_height = 0.479215
hole_offset_from_bottom = 0.005463
plate = cq.Workplane('XY').box(plate_length, plate_width, plate_height, centered=(True, True, False))
hole_center_x = (-plate_length/2) + hole_offset_from_bottom + (hole_length/2)
hole_center_y = 0
result = plate.faces('>Z').workplane(centerOption="CenterOfMass").center(hole_center_x, hole_center_y).rect(hole_length, hole_height, centered=True).cutBlind(-plate_height)
result = result.translate((-0.050509, -0.014477, 0.286873))
result.val().exportStl("MCTS_with_Const.stl")