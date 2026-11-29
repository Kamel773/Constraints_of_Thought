import cadquery as cq
# Dimensions
length = 0.725228
height = 0.103604
quarter = length / 4
half = length / 2
obtuse_offset = 0.0155
# Define vertices for the pentagon-like shape
pts = [
    (0, 0),
    (length, 0),
    (0.932436, quarter + obtuse_offset),
    (1.05676, half),
    (0.932436, length - (quarter + obtuse_offset)),
    (length, length),
    (0, length)
]
# Create the closed wire polygon
wp = cq.Workplane('XY').polyline(pts).close()
# Extrude to specified height
solid = wp.extrude(height)
# Translate so that base is at Z=0, length is along X from 0 to 0.725228
# The base already starts at (0,0), so no X/Y translation needed
# If extrusion is in +Z, base is at Z=0
result = solid
result.val().exportStl("MCTS_with_Const.stl")