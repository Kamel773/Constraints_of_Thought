from cadquery import cq

cq.Workplane("XY").rect(1.5, 0.413793).extrude(0.031034).faces("+Z").fillet(0.025).workplane(offset=-0.031034).rect((1.5 - 1.28276)/2, 0.413793 - 0.31034).cutThruAll().workplane(offset=-0.031034).rect((1.5 - 1.28276)/2, 0.413793 - 0.31034).translate((1.5 - (1.5 - 1.28276), 0)).cutThruAll().val().exportStl("ToT.stl")