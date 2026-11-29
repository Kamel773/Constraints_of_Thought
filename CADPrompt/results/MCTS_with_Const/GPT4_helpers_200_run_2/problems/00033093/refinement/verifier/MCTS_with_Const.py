import cadquery as cq
# Plate dimensions
length = 1.16102
width = 0.0729
height = 1.5
# Hole parameters
dia = 0.072899
# Hole positions (relative to center)
left_hole_x = -length/2 + 0.252909
right_hole_x = length/2 - 0.127776
# The top of the plate is at +height/2 in Z, so holes should be placed in the top face's XY plane
# The holes are 0.595655 from the 'top' (length direction), but since the holes are defined from the top edge in the request, we interpret this as along the length (X) direction.
# However, in the request, 'top' probably refers to the length (since width is very thin), but the specified X positions are already offsets from left/right, so the 0.595655 is a Y offset from the top edge (which is width/2)?
# Since the plate is extruded in Z, and the holes are to be on the top face (Z=+height/2), we interpret 0.595655 as the Y offset from the top edge (width/2), so Y = width/2 - 0.595655
hole_y = width/2 - 0.595655
# Create plate
result = cq.Workplane('XY').box(length, width, height)
# Cut holes through the *thickness* (Z axis), on the top face
result = result.faces('>Z').workplane(centerOption='CenterOfMass').pushPoints([(left_hole_x, hole_y), (right_hole_x, hole_y)]).hole(dia, depth=height)
result.val().exportStl("MCTS_with_Const.stl")
