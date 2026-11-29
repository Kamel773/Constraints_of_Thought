import cadquery as cq
result = cq.Workplane("XY").box(1.40217, 0.062517,0.75)
result = result.union(cq.Workplane("XY").box(1.27174, 0.103421, 0.75).translate((0, 0, 0.75)))
base_width = 1.33696
top_width = base_width - 0.1
result = result.union(cq.Workplane("XY").polyline([(0, 0), (base_width, 0), (base_width - (base_width - top_width) / 2, 0.4* base_width), ((base_width - top_width) / 2, 0.4* base_width)]).close().extrude(0.75).translate((0, 0, 1.5)))
result.val().exportStl("CoV.stl")