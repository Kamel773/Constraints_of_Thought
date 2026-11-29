import cadquery as cq
# Base plate dimensions
plate_length = 0.231564
plate_width = 0.028954
plate_height = 0.926255
# Hole rectangle dimensions
hole_length = 0.12897
hole_height = 0.479215
hole_offset_from_bottom = 0.005463
# Create base plate
result = cq.Workplane('XY').box(plate_length, plate_width, plate_height, centered=(True, True, False))
# Calculate hole center position (relative to plate)
hole_center_x = 0  # Centered in X
hole_center_y = 0  # Centered in Y
hole_center_z = hole_offset_from_bottom + hole_height / 2  # From bottom face
# Cut the hole
result = result.faces('>Z').workplane(origin=(0,0,0), offset=-plate_height + hole_center_z)
result = result.center(hole_center_x, hole_center_y)
result = result.rect(hole_length, hole_height, centered=(True, True)).cutBlind(-plate_height)
# Translate the part
result = result.translate((-0.050509, -0.014477, 0.286873))
# Export as STL
result.val().exportStl("MCTS_with_Const.stl")