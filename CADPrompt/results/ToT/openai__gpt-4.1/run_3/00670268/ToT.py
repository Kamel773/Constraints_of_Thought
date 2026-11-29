import cadquery as cq

# Dimensions
large_cyl_height = 0.75
large_cyl_diam = 0.470339
large_cyl_radius = large_cyl_diam / 2

small_cyl_height = 0.082627
small_cyl_diam = 0.152542
small_cyl_radius = small_cyl_diam / 2

third_cyl_height = 0.190678
third_cyl_diam = 0.075981
third_cyl_radius = third_cyl_diam / 2

padding = 0.247881

# Calculate offset for the small/third cylinder from center of large cylinder
# Place the second cylinder on the bottom face, offset along X
center_to_edge = large_cyl_radius
offset_from_center = center_to_edge - padding - small_cyl_radius

# Start with large cylinder
result = cq.Workplane("XY").circle(large_cyl_radius).extrude(large_cyl_height)

# Add second cylinder (small)
result = result.union(
    cq.Workplane("XY")
    .center(offset_from_center, 0)
    .circle(small_cyl_radius)
    .extrude(small_cyl_height)
)

# Add third cylinder (concentric with second, protruding from the same base)
result = result.union(
    cq.Workplane("XY")
    .center(offset_from_center, 0)
    .circle(third_cyl_radius)
    .extrude(third_cyl_height)
)

# Rotate the entire assembly by -90 degrees around the Y axis
result = result.rotate((0,0,0), (0,1,0), -90)

# Export to STL
result.val().exportStl("ToT.stl")