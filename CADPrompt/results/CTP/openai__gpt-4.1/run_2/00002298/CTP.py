import cadquery as cq
result = (
    cq.Workplane('XY')
    .box(0.75, 0.28043, 0.02045)
    .cut(
        cq.Workplane('XY')
        .center(0, 0.021963)
        .box(0.318403, 0.157741, 0.03045)
    )
    .rotate((0, 0, 0), (1, 0, 0), -90)
)
result.val().exportStl('CTP.stl')