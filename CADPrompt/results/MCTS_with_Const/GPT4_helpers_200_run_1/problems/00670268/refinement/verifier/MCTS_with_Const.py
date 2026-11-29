import cadquery as cq
# The original checker errors are due to incorrect placement of cylinders along the extrude direction after rotation.
# Main cylinder parameters
base_diam = 0.470339
base_height = 0.75
# Second cylinder parameters
second_diam = 0.152542
second_height = 0.082627
# Third cylinder parameters
third_diam = 0.075981
third_height = 0.190678
# Offset from edge (padding)
padding = 0.247881
# Compute offset from center for second and third cylinders
# The offset is from the EDGE, so offset from center = (base_diam/2) - padding
second_cyl_center_x = (base_diam / 2) - padding
second_cyl_center_y = 0
# Build base cylinder
result = cq.Workplane('XY').circle(base_diam / 2).extrude(base_height)
# Add second cylinder (protruding from top base, offset below center)
result = result.union(
    cq.Workplane('XY')
      .center(second_cyl_center_x, second_cyl_center_y)
      .workplane(offset=base_height)
      .circle(second_diam / 2).extrude(second_height)
)
# Add third cylinder, concentric with second and protruding out from its top
result = result.union(
    cq.Workplane('XY')
      .center(second_cyl_center_x, second_cyl_center_y)
      .workplane(offset=base_height + second_height)
      .circle(third_diam / 2).extrude(third_height)
)
# Rotate assembly -90 deg about Y axis
result = result.rotate((0,0,0), (0,1,0), -90)
result.val().exportStl("MCTS_with_Const.stl")
