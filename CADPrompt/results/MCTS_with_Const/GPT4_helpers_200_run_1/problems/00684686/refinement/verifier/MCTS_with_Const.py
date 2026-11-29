import cadquery as cq
# Plate dimensions
plate_length = 0.231564
plate_width = 0.028954
plate_height = 0.926255
# Hole dimensions
hole_length = 0.12897
hole_height = 0.479215
hole_offset_from_bottom = 0.005463
# Create the base plate, bottom face at Z=0
result = cq.Workplane('XY').box(plate_length, plate_width, plate_height, centered=(True, True, False))
# The center Z of the hole relative to the plate bottom:
hole_center_z = hole_offset_from_bottom + hole_height / 2
# Position workplane at the correct height from the bottom face
result = result.faces('>Z').workplane(origin=(0,0,0), offset=-plate_height + hole_center_z)
# Draw and cut the rectangular hole (centered in X and Y)
result = result.rect(hole_length, hole_height, centered=(True, True)).cutBlind(-plate_width)
# Translate the entire part by the required vector
result = result.translate((-0.050509, -0.014477, 0.286873))
# Export as STL
result.val().exportStl("MCTS_with_Const.stl")
