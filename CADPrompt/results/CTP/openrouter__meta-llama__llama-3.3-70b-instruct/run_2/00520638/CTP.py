import cadquery as cq
result = cq.Workplane().rect(1.10769, 0.474725).extrude(0.18989).faces("+Z").circle(0.553845).extrude(0.474725).union(cq.Workplane().rect(0.553845, 0.2373625).extrude(0.2373625)).cut(cq.Workplane().circle(0.097179).extrude(0.474725)).cut(cq.Workplane().rect(0.194358, 0.194358).extrude(0.194358))
arm = cq.Workplane().polyline([(0, 0.316484), (-0.056, 0.483119), (0.553845, 0.613244), (0.553845, 0.434708)]).close().extrude(0.474725)
result = result.union(arm)
result.val().exportStl('CTP.stl')