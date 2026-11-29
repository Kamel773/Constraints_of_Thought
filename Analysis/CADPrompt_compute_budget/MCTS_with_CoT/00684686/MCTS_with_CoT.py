import cadquery as cq
# Base plate dimensions
length = 0.231564
width = 0.028954
height = 0.926255
# Inner rectangle (hole) dimensions
hole_length = 0.12897
hole_height = 0.479215
# Space between bottom of hole and base
bottom_gap = 0.005463
# Translation vector
translate_vec = (-0.050509, -0.014477, 0.286873)
# Create base plate
plate = cq.Workplane("XY").rect(length, width).extrude(height)
# Compute center position for the hole rectangle on the bottom face
# The hole is smaller in length (X) and height (Y), and is offset from the bottom edge by bottom_gap
# The bottom face in CadQuery is at Z=0, rectangle centered at (0,0)
# Plate bounds in Y: from -width/2 to +width/2
# Hole bottom Y: -width/2 + bottom_gap + hole_height/2
hole_center_y = -width/2 + bottom_gap + hole_height/2
# Hole is centered in X
hole_center_x = 0
# Cut the hole from the bottom face
result = plate.faces("<Z").workplane(origin=(0, 0)).center(hole_center_x, hole_center_y).rect(hole_length, hole_height).cutBlind(height)
# Apply translation
result = result.translate(translate_vec)
# Export to STL
result.val().exportStl("MCTS_with_CoT.stl")