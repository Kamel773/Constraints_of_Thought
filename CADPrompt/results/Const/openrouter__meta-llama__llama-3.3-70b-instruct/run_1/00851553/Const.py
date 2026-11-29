from cadquery import cq

cq.Workplane("XY").rect(1.05974, 0.362338).extrude(0.362338).faces("+Z").workplane().rect(0.954546, 0.261039).extrude(-0.314632).val().union(
    cq.Workplane("XY").rect(0.041039, 0.136796).extrude(0.314632).translate((0.509851, -0.068398, -0.314632))
).union(
    cq.Workplane("XY").rect(0.041039, 0.136796).extrude(0.314632).translate((0.509851, 0.068398, -0.314632))
).union(
    cq.Workplane("XY").circle(0.054261).extrude(0.418112).translate((0, 0, -0.314632))
).val().exportStl("Const.stl")