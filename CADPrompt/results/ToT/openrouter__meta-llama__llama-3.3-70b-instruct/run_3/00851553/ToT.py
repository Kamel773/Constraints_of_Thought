from cadquery import cq

cq.Workplane("XY").rect(1.05974, 0.362338).extrude(0.362338).faces("+Z").rect(0.954546, 0.261039).extrude(-0.314632)
workbench = (cq.Workplane("XY")
    .rect(1.05974, 0.362338).extrude(0.362338)
    .faces("+Z")
    .rect(0.954546, 0.261039).extrude(-0.314632)
)

leg1 = (cq.Workplane("XY")
    .rect(0.041039, 0.136796).extrude(0.314632)
    .translate([(1.05974 - 0.041039) / 2, (0.362338 - 0.136796) / 2, -0.314632])
)
leg2 = (cq.Workplane("XY")
    .rect(0.041039, 0.136796).extrude(0.314632)
    .translate([-(1.05974 - 0.041039) / 2, (0.362338 - 0.136796) / 2, -0.314632])
)

rod = (cq.Workplane("XY")
    .circle(0.054261).extrude((1.05974 - 0.041039) / 2 + (1.05974 - 0.041039) / 2)
    .translate([0, (0.362338 - 0.136796) / 2 - 0.108522 / 2, -0.314632 + 0.108522 / 2])
)

result = workbench.union(leg1).union(leg2).union(rod)
result.val().exportStl("ToT.stl")