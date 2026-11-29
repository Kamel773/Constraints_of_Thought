import cadquery as cq

# Dimensions
large_cyl_height = 0.75
large_cyl_diameter = 0.470339
large_cyl_radius = large_cyl_diameter / 2

small_cyl_height = 0.082627
small_cyl_diameter = 0.152542
small_cyl_radius = small_cyl_diameter / 2

third_cyl_height = 0.190678
third_cyl_diameter = 0.075981
third_cyl_radius = third_cyl_diameter / 2

padding = 0.247881  # Offset from edge of large cylinder to center of small cylinder

# Compute center offset for the small cylinder (from large cylinder center)
center_offset = large_cyl_radius - padding

# Step 1: Create the large cylinder
result = cq.Workplane("XY").circle(large_cyl_radius).extrude(large_cyl_height)

# Step 2: Add the small cylinder, positioned slightly below the center on the bottom face
# The bottom face is at Z=0; position the small cylinder's center at (offset, 0, 0)
result = result.union(
    cq.Workplane("XY")
      .workplane(offset=0)  # On bottom face
      .center(center_offset, 0)
      .circle(small_cyl_radius)
      .extrude(small_cyl_height)
)

# Step 3: Add the third cylinder, concentric with the second, protruding outward from its top
# Third cylinder's base at top of small cylinder (z = small_cyl_height), same XY center
result = result.union(
    cq.Workplane("XY")
      .workplane(offset=small_cyl_height)
      .center(center_offset, 0)
      .circle(third_cyl_radius)
      .extrude(third_cyl_height)
)

# Step 4: Rotate the entire assembly by -90 degrees around the Y-axis
result = result.rotate((0, 0, 0), (0, 1, 0), -90)

# Export as STL
result.val().exportStl("CoT_RS.stl")
