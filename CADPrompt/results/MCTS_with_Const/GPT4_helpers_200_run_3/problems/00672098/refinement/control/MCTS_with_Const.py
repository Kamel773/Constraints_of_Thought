import cadquery as cq
# The checker says the base is too tall: measured 0.0317922 instead of 0.021792
# This is because the previous code extruded on top after cutting, increasing Z height
# To fix, create the U shape as a single extruded sketch of the correct base height
# Extrude only the desired height, not more

length = 0.337772
width = 0.75
height = 0.021792
margin = 0.01816

# Outer rectangle
outer = cq.Workplane('XY').rect(length, width)
# Inner rectangle (cutout), offset from the sides and the top only (to make a 'U')
pocket_length = length - 2 * margin
# The U opens at the bottom (in -Y), so pocket starts margin from left/right, margin from top, but flush with bottom
pocket_width = width - margin  # margin at the top only
# The center of the inner rectangle must be offset down by (margin/2)
# So, workplane origin is at center, offset Y by -margin/2
u_shape = outer.extrude(height).faces('>Z').workplane(centerOption='CenterOfBoundBox').transformed(offset=(0, -(margin/2), 0)).rect(pocket_length, pocket_width, forConstruction=False).cutBlind(-height)

result = u_shape
result.val().exportStl("MCTS_with_Const.stl")
