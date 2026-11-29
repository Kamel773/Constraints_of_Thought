import cadquery as cq
# Plate dimensions
plate_length = 0.231564
plate_width = 0.028954
plate_height = 0.926255
# Hole dimensions
hole_length = 0.12897
hole_height = 0.479215
# Offset from bottom of plate to bottom of hole
bottom_offset = 0.005463
# Start with plate
result = cq.Workplane("XY").box(plate_length, plate_width, plate_height)
# Calculate hole position: centered in X and Y, offset from bottom in Z
hole_center_x = 0
hole_center_y = 0
hole_center_z = -plate_height/2 + bottom_offset + hole_height/2
# Cut the rectangular hole through the plate
result = result.faces("-Z").workplane(centerOption="CenterOfMass").transformed(offset=(hole_center_x, hole_center_y, bottom_offset + hole_height/2)).rect(hole_length, hole_height).cutBlind(-plate_height)
# Translate the part
result = result.translate((-0.050509, -0.014477, 0.286873))
# Export STL
result.val().exportStl("MCTS_with_Const.stl")
