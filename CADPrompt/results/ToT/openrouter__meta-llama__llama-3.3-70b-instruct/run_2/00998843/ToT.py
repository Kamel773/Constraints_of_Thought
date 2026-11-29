from cadquery import cq

cq.Workplane("XY").rect(0.5, 0.75).extrude(0.15).union(
    cq.Workplane("XY").rect(0.5, 0.35).translate((0, 0.2, 0.15)).extrude(0.15)
).faces("<Z").hole(0.1).translate((0, 0, -0.075)).val().exportStl("ToT.stl")