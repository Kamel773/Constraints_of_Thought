import cadquery as cq
# Dimensions for the main plate
plate_length = 0.231564
plate_width = 0.028954
plate_height = 0.926255
# Dimensions for the hole
hole_length = 0.12897
hole_height = 0.479215
hole_offset_from_bottom = 0.005463
# Create the rectangular plate
result = cq.Workplane('XY').box(plate_length, plate_width, plate_height, centered=(True, True, False))
# The base face of the plate is at Z=0; place the hole accordingly
# The smaller rectangle (hole) is centered in width, offset from bottom in length
hole_center_x = (-(plate_length / 2)) + (hole_length / 2) + hole_offset_from_bottom
hole_center_y = 0  # centered in Y
# Sketch and cut the hole from the base face
result = result.faces('>Z').workplane(origin=(hole_center_x, hole_center_y)).rect(hole_length, hole_height, centered=True).cutBlind(-plate_height)
# Translate the part as specified
result = result.translate((-0.050509, -0.014477, 0.286873))
# Export to STL
result.val().exportStl("MCTS_with_Const.stl")