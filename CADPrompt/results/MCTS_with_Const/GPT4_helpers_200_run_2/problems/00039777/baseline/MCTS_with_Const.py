import cadquery as cq

# Dimensions
height = 0.103604
length = 0.725228
half_length = length / 2
quarter_length = length / 4
ob_offset = 0.0155

# Compute y offsets
v2_y = quarter_length + ob_offset
v4_y = length - (quarter_length + ob_offset)

# Vertices as per provided coordinates
pts = [
    (0, 0),
    (length, 0),
    (0.932436, v2_y),
    (1.05676, half_length),
    (0.932436, v4_y),
    (length, length),
    (0, length)
]

# Create the closed profile
wire = cq.Workplane("XY").polyline(pts).close()

# Extrude to the specified height
solid = wire.extrude(height)

# Center the solid about XY (since the profile starts at (0,0)), and Z
min_x = min(p[0] for p in pts)
max_x = max(p[0] for p in pts)
min_y = min(p[1] for p in pts)
max_y = max(p[1] for p in pts)
center_x = (min_x + max_x) / 2
center_y = (min_y + max_y) / 2

# Translate so that the object is centered at (0,0,0)
result = solid.translate((-center_x, -center_y, -height/2))

result.val().exportStl("MCTS_with_Const.stl")