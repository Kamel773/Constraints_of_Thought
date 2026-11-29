from cadquery import cq

cq.Workplane("XY").rect(0.75, 0.340821).extrude(0.031444).faces("+Z").fillet(0.01).val().exportStl("CoT_RS.stl")