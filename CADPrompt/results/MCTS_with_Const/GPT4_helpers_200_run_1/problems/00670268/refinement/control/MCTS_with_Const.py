import cadquery as cq
base_diam = 0.470339
base_height = 0.75
second_diam = 0.152542
second_height = 0.082627
third_diam = 0.075981
third_height = 0.190678
offset_from_edge = 0.247881
# Calculate offset from center for the smaller cylinders
second_cyl_center_x = (base_diam / 2) - offset_from_edge
second_cyl_center_y = 0
# Create the main base cylinder
result = cq.Workplane('XY').circle(base_diam / 2).extrude(base_height)
# Add the second (smaller) cylinder
result = result.union(
    cq.Workplane('XY')
      .center(second_cyl_center_x, second_cyl_center_y)
      .transformed(offset=(0, 0, base_height))
      .circle(second_diam / 2).extrude(second_height)
)
# Add the third (smallest) cylinder on top of the second
result = result.union(
    cq.Workplane('XY')
      .center(second_cyl_center_x, second_cyl_center_y)
      .transformed(offset=(0, 0, base_height + second_height))
      .circle(third_diam / 2).extrude(third_height)
)
# Rotate the entire assembly -90 deg about the Y axis
result = result.rotate((0, 0, 0), (0, 1, 0), -90)
result.val().exportStl("MCTS_with_Const.stl")
