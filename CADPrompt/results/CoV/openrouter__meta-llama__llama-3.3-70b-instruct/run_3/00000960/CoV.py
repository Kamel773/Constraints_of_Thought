import cadquery as cq

dimension1 = 0.75

dimension2 = 0.281257

dimension3 = 0.0625

dimension4 = 0.00195

dimension5 = 0.000975

result = cq.Workplane('XY').box(dimension1, dimension1, dimension4)
result2 = result.union(cq.Workplane('XY').translate((dimension1, 0, dimension5)).box(dimension2, dimension3, dimension4))
result2.val().exportStl('CoV.stl')