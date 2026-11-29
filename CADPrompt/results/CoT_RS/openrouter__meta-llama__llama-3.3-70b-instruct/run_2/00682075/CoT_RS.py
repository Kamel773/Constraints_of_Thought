from cadquery import cq

cq.Workplane("XY").rect(0.75, 0.5).union(
    cq.Workplane("XY").rect(0.5, 0.5).translate((0.125, 0))
).union(
    cq.Workplane("XY").rect(0.25, 0.5).translate((0.25, 0))
).extrude(0.25).translate((0.375,0.25, -20659)).val().exportStl("CoT_RS.stl")