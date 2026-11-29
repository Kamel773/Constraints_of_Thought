import cadquery as cq
result = cq.Workplane('XY').polyline([(0, 0), (1.04094, 0), (0, 0.465517)]).close().extrude(0.75)
result.val().exportStl('CoV.stl')