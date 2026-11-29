import cadquery as cq
result = cq.Workplane('XY').circle(0.988192/2).extrude(0.75)
result = result.faces('>>Z').workplane().polygon(8, 0.79436/2).cutThruAll()
result.val().exportStl('CoV.stl')