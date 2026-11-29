import cadquery as cq

# Parameters
length = 0.725228
height = 0.103604
quarter = length / 4
half = length / 2
ob_angle_offset = 0.0155

# Vertices for polygon (given in description)
pts = [
    (0, 0),
    (length, 0),
    (0.932436, quarter + ob_angle_offset),
    (1.05676, half),
    (0.932436, length - (quarter + ob_angle_offset)),
    (length, length),
    (0, length)
]

# Create 2D polyline in XY plane
wp = cq.Workplane("XY").polyline(pts).close()

# Extrude to height
solid = wp.extrude(height)

# Center object in XY (find bounding box and translate)
# Calculate centroid shift (object is axis-aligned, so can center by bounding box)
bb = solid.val().BoundingBox()
center_x = (bb.xmax + bb.xmin) / 2
center_y = (bb.ymax + bb.ymin) / 2
centered = solid.translate((-center_x, -center_y, 0))

centered.val().exportStl("MCTS_with_CoT.stl")