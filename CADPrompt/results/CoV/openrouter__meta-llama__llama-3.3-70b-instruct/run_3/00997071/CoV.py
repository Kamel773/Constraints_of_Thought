import cadquery as cq

dd = 0.636792
sd = 0.56638
sw = 0.113207
sh = 0.141509
e = 0.099057
r = 0.318396 / 2

main_rect = cq.Workplane('XY').rect(dd, sd).extrude(e)
smaller_rect = cq.Workplane('XY').rect(dd + sw*2, sh).extrude(e)
combined_shape = main_rect.union(smaller_rect.translate((dd/2- (dd + sw*2)/2, 0))).union(smaller_rect.translate((-(dd/2- (dd + sw*2)/2), 0)))
result = combined_shape.cut(cq.Workplane('XY').circle(r).extrude(e))
result.val().exportStl('CoV.stl')