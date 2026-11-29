import cadquery as cq

# Dimensions
length = 1.5          # X direction
width = 1.2           # Y direction
height = 0.15         # Z direction
large_hole_d = 0.675
small_hole_d = 0.1968
edge_offset = 0.033   # Distance from small hole center to nearest X edge

# Base rectangle
base = cq.Workplane('XY').box(length, width, height)

# Central large hole (centered)
hole_plane = base.faces('>Z').workplane(centerOption='CenterOfBoundBox')
with_large_hole = hole_plane.hole(large_hole_d)

# Calculate X positions for small holes
x_left = -(length/2) + edge_offset + (small_hole_d/2)
x_right = (length/2) - edge_offset - (small_hole_d/2)

# Both small holes are centered in Y
small_hole_y = 0

# Add small holes on left and right
done = (
    with_large_hole
    .faces('>Z')
    .workplane(centerOption='CenterOfBoundBox')
    .pushPoints([(x_left, small_hole_y), (x_right, small_hole_y)])
    .hole(small_hole_d)
)

done.val().exportStl("CoT.stl")