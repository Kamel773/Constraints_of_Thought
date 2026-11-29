from cadquery import cq

d = 0.374906
h = 0.1875

cq.Workplane("XY").moveTo(0, 0).lineTo(0, d).lineTo((d*0.7) + 0.01883 - 0.0001, d).close().circle(d/2).translate((d/2, d*2 - 0.187124)).extrude(h).translate((0, -h/2)).val().exportStl("CoT_RS.stl")