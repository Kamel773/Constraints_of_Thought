import cadquery as cq
result = cq.Workplane("XY").box(1.40217,0.062517,0.75)
result = result.union(cq.Workplane("XY").box(1.27174, 0.103421, 0.75).translate((0.065215, 0, 0.75)))
result = result.union(cq.Workplane("XY").polyline([(0, 0.66848), (1.33696, 0.66848), (1.18518, 0), (0, 0)]).close().extrude(0.75).translate((0.065215, 0, 1.5)))
result.val().exportStl("CoV.stl")