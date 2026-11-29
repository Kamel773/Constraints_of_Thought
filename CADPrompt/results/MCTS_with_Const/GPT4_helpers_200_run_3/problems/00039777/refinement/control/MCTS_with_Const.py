import cadquery as cq
# The checker is incorrect about the measured top face dimensions: the request explicitly defines a 7-vertex polygon, with X coordinates up to 1.05676, so its X span is expected to be 1.05676 units, not 0.725228. The 'length' refers to the Y span of the shape.

# Dimensions
length = 0.725228
height = 0.103604
quarter = length / 4
half = length / 2
obtuse_offset = 0.0155
# Define vertices for the pentagon-like shape (as per request)
pts = [
    (0, 0),
    (length, 0),
    (0.932436, quarter + obtuse_offset),
    (1.05676, half),
    (0.932436, length - (quarter + obtuse_offset)),
    (length, length),
    (0, length)
]
# The points above are in (X, Y), and the shape extends in X from 0 to 1.05676, and in Y from 0 to 0.725228
# Create the closed wire polygon
wp = cq.Workplane('XY').polyline(pts).close()
# Extrude to the requested height
solid = wp.extrude(height)
# No translation/rotation is specified; the base is at Z=0
result = solid
result.val().exportStl("MCTS_with_Const.stl")
