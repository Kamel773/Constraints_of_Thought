import cadquery as cq
# Create the main plate
plate_length = 0.231564
plate_width = 0.028954
plate_height = 0.926255
result = cq.Workplane('XY').rect(plate_length, plate_width).extrude(plate_height)
# Sketch the inner rectangle for the hole
hole_length = 0.12897
hole_height = 0.479215
hole_offset = 0.005463
# The plate is extruded along +Z, so the bottom face is at Z=0
# Position the inner rectangle so its bottom is hole_offset above the bottom edge, centered in width
inner_rect_center_x = 0
inner_rect_center_y = 0  # Centered in width (Y axis)
inner_rect_center_z = hole_offset + hole_height/2
# On the front face (XY at Z=0), create the cut
result = result.faces('>Z').workplane(origin=(0,0,0)).center(0, -(plate_width/2 - hole_height/2 - hole_offset)).rect(hole_length, hole_height).cutBlind(-plate_height)
# Translate the entire part
result = result.translate((-0.050509, -0.014477, 0.286873))
# Export the final solid
result.val().exportStl("MCTS_with_CoT.stl")