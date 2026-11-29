import cadquery as cq
result = cq.Workplane('XY').box(1.10769, 0.474725, 0.18989)
result = result.union(cq.Workplane('XY').circle(0.553845).extrude(0.474725).translate((0, 0, 0.18989)))
result = result.union(cq.Workplane('XY').circle(0.553845).extrude(0.237362).translate((0, 0, 0.18989 +0.474725)))
result = result.cut(cq.Workplane('XY').circle(97.179).extrude(0.711087).translate((0, 0, 0.18989)))
result = result.cut(cq.Workplane('XY').box(0.194358, 0.194358, 0.711087).translate((0, 0, -0.355544 + 0.18989)))
result = result.union(cq.Workplane('XY').polyline([(0, 0.316484), (-0.056, 0.483119), (0.553845, 0.613244), (0.553845, 0.434708)]).close().extrude(0.474725))
result = result.rotate((0, 0, 0), (0, 0, 1), 0)
result.val().exportStl('CoV.stl')