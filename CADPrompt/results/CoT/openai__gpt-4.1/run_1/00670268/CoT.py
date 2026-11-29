import cadquery as cq

# Dimensions
main_cyl_height = 0.75
main_cyl_diameter = 0.470339
main_cyl_radius = main_cyl_diameter / 2

small_cyl_height = 0.082627  # 1/8th of main height
small_cyl_diameter = 0.152542  # 1/4th of main diameter
small_cyl_radius = small_cyl_diameter / 2

inner_cyl_height = 0.190678  # twice small_cyl_height
inner_cyl_diameter = 0.075981  # half small_cyl_diameter
inner_cyl_radius = inner_cyl_diameter / 2

# Padding from edge of main cylinder
padding = 0.247881

# Calculate offset for small cylinder from center (on X axis)
# Place so that the edge of small cylinder is 'padding' from the edge of the main cylinder
# Offset = (main_cyl_radius - padding) - small_cyl_radius
small_cyl_offset = (main_cyl_radius - padding) - small_cyl_radius

# Start with main cylinder, centered at (0,0,0)
obj = cq.Workplane("XY").circle(main_cyl_radius).extrude(main_cyl_height)

# Add the small cylinder to the bottom face, offset along X
obj = obj.union(
    cq.Workplane("XY")
      .workplane(offset=0)  # attach to bottom face at z=0
      .center(small_cyl_offset, 0)
      .circle(small_cyl_radius)
      .extrude(small_cyl_height)
)

# Add the inner (third) cylinder, concentric with the small cylinder, protruding from it
obj = obj.union(
    cq.Workplane("XY")
      .workplane(offset=small_cyl_height)  # start on top of small cylinder
      .center(small_cyl_offset, 0)
      .circle(inner_cyl_radius)
      .extrude(inner_cyl_height)
)

# Rotate the entire assembly by -90 degrees around Y-axis
obj = obj.rotate((0, 0, 0), (0, 1, 0), -90)

# Export to STL
obj.val().exportStl("CoT.stl")
