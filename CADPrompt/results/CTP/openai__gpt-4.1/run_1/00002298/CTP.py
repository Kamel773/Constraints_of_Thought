import cadquery as cq
L = 0.75
W = 0.28043
H = 0.02045
l_cut = 0.318403
w_cut = 0.157741
y_offset = 0.021963
# CadQuery's box does not accept 'center' as an argument. The box is always centered on the workplane origin.
main_prism = cq.Workplane('XY').box(L, W, H)
# rect's 'center' argument defaults to True and must not be given explicitly in recent CadQuery.
cutout = main_prism.workplane(offset=0).center(0, y_offset).rect(l_cut, w_cut).cutBlind(-H)
rotated = cutout.rotate((0, 0, 0), (1, 0, 0), -90)
bbox = rotated.val().BoundingBox()
center_shift = (-(bbox.xmax + bbox.xmin) / 2, -(bbox.ymax + bbox.ymin) / 2, -(bbox.zmax + bbox.zmin) / 2)
result = rotated.translate(center_shift)
result.val().exportStl('CTP.stl')