import cadquery as cq

# Larger rectangle (the 'door') parameters
large_length = 0.416808
large_width = 0.033235
large_height = 0.75

# Smaller rectangle (the 'hinge') parameters
small_length = 0.211685
small_width = 0.065736
small_height = 0.411987

# Padding from the base of the door
padding = 0.0065309

# Create the larger rectangle (door) in the X-Y plane, centered at origin
large_rect = (
    cq.Workplane("XY")
    .rect(large_length, large_width)
    .extrude(large_height)
)

# The hinge should be in the Y-Z plane, centered at the same point as the door
# After rotating, its local X axis becomes global Y, and its local Y axis becomes global -X
# We want to connect it to the side of the door (let's use the +X edge)
# The hinge is extruded along the local Z, so after rotation, it's still along global Z

# Calculate translation:
# - To align the hinge's length with the door's height, but hinge is shorter
# - Place hinge such that its bottom face is padding above the base of the door
# - The hinge's width (after rotation) sits flush with the side of the door, so its center is at (large_length/2 + small_width/2, 0, ...)
# - Center the hinge in Z: its base at padding above the door's base, so center at (small_height/2 + padding)

hinge_center_x = large_length/2 + small_width/2
hinge_center_y = 0
hinge_center_z = small_height/2 + padding

small_rect = (
    cq.Workplane("XY")
    .rect(small_length, small_width)
    .extrude(small_height)
    .rotate((0,0,0), (0,0,1), 90)  # Rotate 90 deg around Z-axis
    .translate((hinge_center_x, hinge_center_y, hinge_center_z))
)

# Combine the two solids
result = large_rect.union(small_rect)

# Export as STL
result.val().exportStl("CoT.stl")
