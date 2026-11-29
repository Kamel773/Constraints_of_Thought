import cadquery as cq
# Plate dimensions
plate_length = 0.231564
plate_width = 0.028954
plate_height = 0.926255
# Inner rectangle (hole) dimensions
hole_length = 0.12897
hole_height = 0.479215
bottom_offset = 0.005463
# Create main plate
result = cq.Workplane('XY').box(plate_length, plate_width, plate_height, centered=(True, True, False))
# Calculate inner rectangle center position on the front face (XZ plane at y = plate_width/2)
hole_center_x = 0
hole_center_z = bottom_offset + hole_height/2
# Cut the rectangular hole through the plate
result = result.faces('>Y').workplane(origin=(0, 0, 0))\
    .center(hole_center_x, hole_center_z)\
    .rect(hole_length, hole_height, centered=(True, True))\
    .cutBlind(-plate_width)
# Translate the part to the desired position
result = result.translate((-0.050509, -0.014477, 0.286873))
# Export to STL
result.val().exportStl("MCTS_with_Const.stl")