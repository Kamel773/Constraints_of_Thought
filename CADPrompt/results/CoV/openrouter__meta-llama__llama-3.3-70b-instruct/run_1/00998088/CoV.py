import cadquery as cq

cq.Workplane('XY').rect(1.5, 0.413793).extrude(0.031034).faces('+Z').rect((1.5 - 1.28276) / 2, 0.413793 - 0.31034).fillet(25).cutThruAll().faces('-Z').rect((1.5 - 1.28276) / 2, 0.413793 - 0.31034).fillet(25).cutThruAll().val().exportStl('CoV.stl')