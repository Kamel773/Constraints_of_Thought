import cadquery as cq

result = cq.Workplane("XY").box(1.10769, 0.474725,0.18989)

cylinder = cq.Workplane("XY").circle(0.5*1.10769/2).extrude(0.474725)
result = result.union(cylinder.translate((1.10769/2 - 0.5*1.10769/2, 0, 0.18989)))

connector = cq.Workplane("XY").circle(0.5*1.10769/2).extrude(0.2373625)
result = result.union(connector.translate((1.10769/2 - 0.5*1.10769/2, 0, 0.18989 +0.474725)))

inner_cylinder = cq.Workplane("XY").circle(0.194358/2).extrude(0.474725)
result = result.cut(inner_cylinder.translate((1.10769/2 - 0.194358/2, 0, 0.18989)))

inner_box = cq.Workplane("XY").box(0.194358, 0.194358, 0.2373625)
result = result.cut(inner_box.translate((1.10769/2 - 0.194358/2, 0, 0.18989 +0.474725)))

arm = cq.Workplane("XY").polyline([(0, 0.316484), (-0.056, 0.483119), (1.10769/2, 0.613244), (1.10769/2,.434708)]).close().extrude(0.474725)
result = result.union(arm.translate((0, -0.474725/2, 0)))

result = result.rotate((0,0,0), (0,1,0), 90)
result.val().exportStl("CoV.stl")