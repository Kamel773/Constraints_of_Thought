import cadquery as cq
# Dimensions
length = 0.00875
width = 0.74801
height = 0.03125
cutout_width = 0.1625
cutout_height = 0.0125
cutout_offset_x = 0.01875
# Create base solid centered at origin
result = cq.Workplane('XY').box(length, width, height)
# Calculate cutout center position
cutout_center_x = -length/2 + cutout_offset_x + cutout_width/2
cutout_center_y = width/2 - cutout_height/2
cutout_center_z = 0  # Centered in Z for through cut
# Add the cutout (rectangular pocket)
result = result.faces('>Z').workplane(origin=(cutout_center_x, cutout_center_y)).rect(cutout_width, cutout_height).cutBlind(-height)
result.val().exportStl("MCTS_with_Const.stl")