import cadquery as cq
import math

# Dimensions
large_cyl_diam = 0.470339
large_cyl_height = 0.75

small_cyl_diam = 0.152542
small_cyl_height = 0.082627

third_cyl_diam = 0.075981
third_cyl_height = 0.190678

edge_padding = 0.247881

# Calculate offset from center for second cylinder
# Offset = (large_cyl_diam/2) - (small_cyl_diam/2) - edge_padding
second_cyl_offset = (large_cyl_diam/2) - (small_cyl_diam/2) - edge_padding

# Start with the large cylinder, centered at (0,0,0), base at z=0
top = cq.Workplane("XY").circle(large_cyl_diam/2).extrude(large_cyl_height)

# Add the second (smaller) cylinder, on the bottom base, offset along X by second_cyl_offset
second_cyl_center_x = second_cyl_offset
second_cyl_center_y = 0
second_cyl_base_z = 0  # On the bottom face

top = top.union(
    cq.Workplane("XY")
    .center(second_cyl_center_x, second_cyl_center_y)
    .circle(small_cyl_diam/2)
    .extrude(small_cyl_height)
)

# Add the third cylinder, concentric with the second, protruding from its exposed face
third_cyl_base_z = small_cyl_height  # Start at top face of second cylinder

top = top.union(
    cq.Workplane("XY")
    .center(second_cyl_center_x, second_cyl_center_y)
    .workplane(offset=third_cyl_base_z)
    .circle(third_cyl_diam/2)
    .extrude(third_cyl_height)
)

# Rotate the whole assembly -90 degrees around Y axis
top = top.rotate((0,0,0), (0,1,0), -90)

# Export as STL
top.val().exportStl("MCTS.stl")