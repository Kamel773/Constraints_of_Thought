import cadquery as cq
result = (
    cq.Workplane('XY')
        .circle(0.475)
        .extrude(0.475)
)
.union(
    cq.Workplane('XY')
        .rect(0.76, 0.7)
        .extrude(0.0275)
        .translate((0, 0, 0.475))
)
result.val().exportStl('CTP.stl')