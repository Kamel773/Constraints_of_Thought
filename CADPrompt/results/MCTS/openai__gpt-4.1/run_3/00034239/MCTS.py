import cadquery as cq

# Parameters
dx = 1.5    # Length (X)
dy = 1.2    # Width (Y)
dz = 0.15   # Height (Z)

big_hole_dia = 0.675
small_hole_dia = 0.1968
edge_offset = 0.033  # Distance from left/right edge to small hole center

# Calculate center-to-center X offsets for small holes
half_length = dx / 2
small_hole_x = half_length - edge_offset  # X position for left/right holes

# Build base rectangle and extrude
result = (
    cq.Workplane("XY")
    .rect(dx, dy)
    .extrude(dz)
)

# Cut central large hole
result = (
    result
    .faces('>Z')
    .workplane(centerOption='CenterOfBoundBox')
    .hole(big_hole_dia)
)

# Cut left and right small holes
# Both are centered in Y, at X positions +/-small_hole_x
result = (
    result
    .faces('>Z')
    .workplane(centerOption='CenterOfBoundBox')
    .pushPoints([(-small_hole_x, 0), (small_hole_x, 0)])
    .hole(small_hole_dia)
)

# Export as STL
result.val().exportStl("MCTS.stl")