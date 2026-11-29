import cadquery as cq
# Define parameters
cyl_diam = 0.249945
cyl_height = 0.75
z_offset = 0.125404
center_y = -0.5 * cyl_height
# Create first cylinder at origin
cyl1 = cq.Workplane('XY').circle(cyl_diam / 2).extrude(cyl_height)
# Create second cylinder, translated along Z
cyl2 = cq.Workplane('XY').circle(cyl_diam / 2).extrude(cyl_height).translate((0, 0, z_offset))
# Subtract second cylinder from first to make crescent
crescent = cyl1.cut(cyl2)
# Translate to center in Y
result = crescent.translate((0, center_y, 0))
# Export result as STL
result.val().exportStl("MCTS_with_Const.stl")