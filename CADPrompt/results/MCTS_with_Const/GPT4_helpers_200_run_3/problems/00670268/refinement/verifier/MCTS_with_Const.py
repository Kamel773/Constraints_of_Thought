import cadquery as cq

main_diam = 0.470339
main_height = 0.75
small_diam = 0.152542
small_height = 0.082627
third_diam = 0.075981
third_height = 0.190678
padding = 0.247881

main_cyl = cq.Workplane("XY").circle(main_diam / 2).extrude(main_height)

offset_x = (main_diam / 2) - padding - (small_diam / 2)

second_cyl = (
    cq.Workplane("XY")
    .center(offset_x, 0)
    .circle(small_diam / 2)
    .extrude(-small_height)
)

third_cyl = (
    cq.Workplane("XY")
    .center(offset_x, 0)
    .workplane(offset=-small_height)
    .circle(third_diam / 2)
    .extrude(-third_height)
)

assembly = main_cyl.union(second_cyl).union(third_cyl)

result = assembly.rotate((0,0,0), (0,1,0), -90)

result.val().exportStl("MCTS_with_Const.stl")
