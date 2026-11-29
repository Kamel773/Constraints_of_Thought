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
# Calculate center positions for hole sketch
# Plate origin is at (0,0) on the bottom face
# Hole center X: centered along X
hole_center_x = 0
# Hole center Y: centered along Y
hole_center_y = 0
# Hole center Z: bottom_offset + hole_height/2 (from bottom of plate)
hole_center_z = -plate_height/2 + bottom_offset + hole_height/2
# Start with plate
result = cq.Workplane("XY").box(plate_length, plate_width, plate_height)
# Cut the rectangular hole
result = result.faces("-Z").workplane().transformed(offset=(0, 0, bottom_offset + hole_height/2)).rect(hole_length, hole_height).cutBlind(-plate_height)
# Translate the part
result = result.translate((-0.050509, -0.014477, 0.286873))
# Export STL
result.val().exportStl("MCTS_with_Const.stl")