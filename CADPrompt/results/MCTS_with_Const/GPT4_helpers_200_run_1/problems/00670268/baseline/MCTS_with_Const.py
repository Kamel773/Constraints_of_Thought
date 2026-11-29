import cadquery as cq
base_diam = 0.470339
base_height = 0.75
second_diam = 0.152542
second_height = 0.082627
third_diam = 0.075981
third_height = 0.190678
offset_from_center = 0.247881
result = cq.Workplane('XY').circle(base_diam/2).extrude(base_height)
second_cyl_center_x = offset_from_center
second_cyl_center_y = 0
second_cyl_base_z = base_height
result = result.union(
    cq.Workplane('XY')
    .center(second_cyl_center_x, second_cyl_center_y)
    .transformed(offset=(0,0,base_height))
    .circle(second_diam/2).extrude(second_height)
)
third_cyl_base_z = base_height + second_height
result = result.union(
    cq.Workplane('XY')
    .center(second_cyl_center_x, second_cyl_center_y)
    .transformed(offset=(0,0,third_cyl_base_z))
    .circle(third_diam/2).extrude(third_height)
)
result = result.rotate((0,0,0), (0,1,0), -90)
result.val().exportStl("MCTS_with_Const.stl")