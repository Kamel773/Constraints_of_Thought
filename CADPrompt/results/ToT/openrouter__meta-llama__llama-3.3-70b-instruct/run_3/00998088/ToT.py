from cadquery import cq

cq.Workplane("XY").rect(1.5, 0.413793).extrude(0.031034).faces("+Z").fillet(0.025).workplane().split(
    [cq.Workplane("XY").rect((1.5-1.28276)/2, 0.413793-0.31034).extrude(-0.031034),
     cq.Workplane("XY").rect((1.5-1.28276)/2, 0.413793-0.31034).extrude(-0.031034).translate((1.5-((1.5-1.28276)/2)*2,0,0))]
).val().exportStl("ToT.stl")