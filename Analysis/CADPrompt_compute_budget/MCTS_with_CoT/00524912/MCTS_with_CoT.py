import cadquery as cq
# Dimensions
large_length = 0.416808
large_width = 0.033235
large_height = 0.75
small_length = 0.211685
small_width = 0.065736
small_height = 0.411987
padding = 0.0065309
# Create the large rectangle (door) in X-Y plane, centered at origin
large_rect = cq.Workplane('XY').rect(large_length, large_width).extrude(large_height)
# The center of the large rectangle is at (0, 0, large_height/2)
# The small rectangle (hinge) should be in the Y-Z plane, centered as described, rotated 90deg about Z
# It needs to be connected at one edge to the large rectangle, with a base padding
# The contact will be along the X axis (since it's rotated)
# The hinge should be placed so that its face at X = -(large_length/2) touches the door's edge, with the bottom of the hinge at Z = padding above the door's base
small_center_x = -large_length/2 - small_width/2  # since after rotation, width extends along X
small_center_y = 0
small_center_z = -large_height/2 + padding + small_height/2
small_rect = (
    cq.Workplane('XY')
    .rect(small_length, small_width)
    .extrude(small_height)
    .rotate((0,0,0), (0,0,1), 90)
    .translate((small_center_x, small_center_y, small_center_z))
)
result = large_rect.union(small_rect)
result.val().exportStl("MCTS_with_CoT.stl")