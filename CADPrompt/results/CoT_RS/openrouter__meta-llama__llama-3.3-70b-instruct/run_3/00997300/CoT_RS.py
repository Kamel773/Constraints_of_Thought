from cadquery import cq

result = cq.Workplane("XY").circle(0.75).extrude(0.375).holes(
    [
        cq.Workplane("XY").circle(0.09375).extrude(0.375),
        cq.Workplane("XY").circle(0.05625).extrude(0.375).translate((0.24375, 0, 0)),
        cq.Workplane("XY").circle(0.05625).extrude(0.375).translate((0.121875, 0.211625, 0)),
        cq.Workplane("XY").circle(0.05625).extrude(0.375).translate((0.121875, -0.211625, 0))
    ]
).val()
result.exportStl("CoT_RS.stl")