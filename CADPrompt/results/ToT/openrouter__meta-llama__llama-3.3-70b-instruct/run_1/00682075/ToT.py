from cadquery import cq

cq.Workplane("XY").rect(0.75, 0.5).extrude(0.25).union(
    cq.Workplane("XY").rect(0.75 - 0.25, 0.5).translate((0, 0, 0.25)).extrude(0.25)
).union(
    cq.Workplane("XY").rect(0.75 - 0.25*2, 0.5).translate((0, 0, 0.25*2)).extrude(0.25)
).translate((0.375, -0.25, -0.020659)).val().exportStl("ToT.stl")