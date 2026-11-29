import cadquery as cq
result = (
    cq.Workplane()
    .circle(0.485133 / 2)
    .circle(0.157385 / 2)
    .rect(0.993343 - 0.485133 / 2 - 0.157385 / 2, 0.243343)
    .extrude(0.243343)
)
result.val().exportStl('CTP.stl')