import cadquery as cq
plate_length = 0.231564
plate_width = 0.028954
plate_height = 0.926255
hole_length = 0.12897
hole_height = 0.479215
bottom_offset = 0.005463
plate = cq.Workplane("XY").box(plate_length, plate_width, plate_height)
hole_center_z = -plate_height/2 + bottom_offset + hole_height/2
plate_with_hole = plate.faces("-Z").workplane(origin=(0,0,hole_center_z)).rect(hole_length, hole_height).cutBlind(-plate_width)
result = plate_with_hole.translate((-0.050509, -0.014477, 0.286873))
result.val().exportStl("MCTS_with_Const.stl")