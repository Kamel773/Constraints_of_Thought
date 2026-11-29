import cadquery as cq

cq.Workplane("XY").rect(0.448905,0.75).extrude(-0.136861).faces("<Z").workplane().center(0, 0.104015/2+ 0.229927/2).rect(0.328467,0.229927).cutThruAll().faces("<Z").workplane().center(0, -0.104015/2- 0.229927/2).rect(0.328467,0.229927).cutThruAll().val().exportStl("CoV.stl")