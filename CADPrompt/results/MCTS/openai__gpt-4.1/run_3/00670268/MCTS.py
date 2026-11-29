import cadquery as cq

# Dimensions
main_diameter = 0.470339
main_height = 0.75
second_diameter = 0.152542
second_height = 0.082627
third_diameter = 0.075981
third_height = 0.190678
padding = 0.247881

# Create main cylinder (centered at origin, along Z)
main_cyl = cq.Workplane("XY").circle(main_diameter/2).extrude(main_height)

# Calculate placement for the second cylinder (on bottom face, offset from center)
# Place on z=0 face, offset along X by (main_radius - padding - second_radius)
main_radius = main_diameter/2
second_radius = second_diameter/2
second_offset = main_radius - padding - second_radius  # distance from center to center of second cylinder

# Add the second cylinder (protruding from base, so extrude in +Z from z=0)
body = main_cyl.union(
    cq.Workplane("XY")
      .center(second_offset, 0)
      .circle(second_radius)
      .extrude(second_height)
)

# Add the third cylinder, concentric with second, on top of the second cylinder
third_radius = third_diameter/2
body = body.union(
    cq.Workplane("XY")
      .center(second_offset, 0)
      .workplane(offset=second_height)
      .circle(third_radius)
      .extrude(third_height)
)

# Rotate the whole assembly by -90 degrees around Y axis
body = body.rotate((0,0,0), (0,1,0), -90)

# Export to STL
body.val().exportStl("MCTS.stl")