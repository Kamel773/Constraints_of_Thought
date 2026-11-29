import cadquery as cq
result = cq.Workplane('XY').polyline([(0,0), (0.20312,0), (0.20312,0.20312), (0, 0.20312)]).close().extrude(0.75)
result.val().exportStl('CoV.stl')