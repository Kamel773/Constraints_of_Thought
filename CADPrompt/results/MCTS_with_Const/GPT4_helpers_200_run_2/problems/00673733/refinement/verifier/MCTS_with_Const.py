import cadquery as cq
# The checker measured the cylinder height as 0.125482 instead of 0.75.
# This suggests the cylinder's axis was along Z, but the translation along Z overlapped them along their extrusion axis.
# The request uses width (0.75) and diameter (0.249945), and says to translate along Z.
# To satisfy this, the cylinders should be extruded along Y (width = 0.75 along Y), and the translation should be along Z as requested.

cyl_diam = 0.249945
cyl_height = 0.75
z_offset = 0.125404
center_y = -0.5 * cyl_height

# Create first cylinder extruded along Y (width)
cyl1 = cq.Workplane('XZ').circle(cyl_diam / 2).extrude(cyl_height)
# Create second cylinder, shifted along Z
cyl2 = cq.Workplane('XZ').circle(cyl_diam / 2).extrude(cyl_height).translate((0, 0, z_offset))
# Subtract second cylinder from first to make crescent
crescent = cyl1.cut(cyl2)
# Translate to center in Y (width direction)
result = crescent.translate((0, center_y, 0))
# Export result as STL
result.val().exportStl("MCTS_with_Const.stl")
