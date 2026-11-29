import cadquery as cq
result = cq.Workplane('XY').box(0.747683, 0.747683, 0.747683)
result2 = cq.Workplane('XY').polyline([(-0.186921/2, -0.186921/2), (0.186921/2, -0.186921/2), (0.186921/2, 0.186921/2), (-0.186921/2,0.186921/2), (-0.186921/2, -0.186921/2)]).close().extrude(0.747683)
result = result.union(result2.translate((0.280381, 0.280381, 0)))
result.val().exportStl('CoV.stl')