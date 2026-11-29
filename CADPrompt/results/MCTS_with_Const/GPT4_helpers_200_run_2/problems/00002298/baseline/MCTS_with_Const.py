import cadquery as cq
# Dimensions
L = 0.75
W = 0.28043
H = 0.02045
cut_L = 0.318403
cut_W = 0.157741
offset_W = 0.021963
# Create base prism
result = cq.Workplane('XY').box(L, W, H)
# Calculate cut-out center position
cut_center_x = 0  # centered along length
cut_center_y = offset_W  # offset above width center
cut_center_z = H/2 + 0.001  # Start slightly above top surface to ensure full cut
# Cut the pocket
result = result.faces('>Z').workplane(centerOption='CenterOfMass').center(cut_center_x, cut_center_y).rect(cut_L, cut_W).cutBlind(-H-0.002)
# Rotate the part by -90 deg around x-axis
result = result.rotate((0,0,0), (1,0,0), -90)
# Center the part in 3D space
bbox = result.val().BoundingBox()
dx = (bbox.xmax + bbox.xmin)/2
dy = (bbox.ymax + bbox.ymin)/2
dz = (bbox.zmax + bbox.zmin)/2
result = result.translate((-dx, -dy, -dz))
# Export as STL
result.val().exportStl("MCTS_with_Const.stl")