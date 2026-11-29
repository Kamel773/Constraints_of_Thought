from cadquery import cq

cylinder = cq.Workplane("XY").cylinder(0.01131, 0.75)
holes = (
    cq.Workplane("XY")
    .circle(0.007738).extrude(-0.05)
    .translate((0, 0, 0.7))
    .union(
        cq.Workplane("XY")
        .circle(0.007738).extrude(-0.05)
        .translate((0.004167, 0, 0.06399))
    )
    .union(
        cq.Workplane("XY")
        .circle(0.007738).extrude(-0.05)
        .translate((0.123228, 0, 0.06399))
    )
)
result = cylinder.cut(holes)
result = result.rotate((0, 0, 0), (0, 1, 0), 90).translate((0, 0, 0))
result.val().exportStl("CoT.stl")