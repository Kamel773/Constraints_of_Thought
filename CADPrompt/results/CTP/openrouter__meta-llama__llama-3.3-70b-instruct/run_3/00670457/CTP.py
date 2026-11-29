import cadquery as cq
result = cq.Workplane().rect(0.120604, 0.051687).extrude(0.75) + cq.Workplane().polygon(4, 0.120604).extrude(0.75)
result.val().exportStl('CTP.stl')