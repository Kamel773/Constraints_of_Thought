import cadquery as cq

# Main cylinder parameters
main_height = 0.75
main_diameter = 0.470339
main_radius = main_diameter / 2

# Second cylinder parameters
second_height = 0.082627
second_diameter = 0.152542
second_radius = second_diameter / 2

# Third cylinder parameters
third_height = 0.190678
third_diameter = 0.075981
third_radius = third_diameter / 2

# Offset (padding) from center for the second and third cylinders
padding = 0.247881

# Determine the offset for the center of the second cylinder:
# From the center, move along X axis by (main_radius - padding)
second_cyl_x = main_radius - padding

# Build main cylinder
result = cq.Workplane("XY").circle(main_radius).extrude(main_height)

# Add second cylinder protruding from the top face, offset along X
result = result.union(
    cq.Workplane("XY")
      .center(second_cyl_x, 0)
      .workplane(offset=main_height)
      .circle(second_radius)
      .extrude(second_height)
)

# Add third cylinder concentric with the second, protruding from its top face
result = result.union(
    cq.Workplane("XY")
      .center(second_cyl_x, 0)
      .workplane(offset=main_height + second_height)
      .circle(third_radius)
      .extrude(third_height)
)

# Rotate entire assembly by -90 deg around Y-axis
result = result.rotate((0, 0, 0), (0, 1, 0), -90)

result.val().exportStl("MCTS_with_CoT.stl")