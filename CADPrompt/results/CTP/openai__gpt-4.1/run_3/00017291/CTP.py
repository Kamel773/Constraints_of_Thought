import cadquery as cq
cube = cq.Workplane('XY').box(0.747683, 0.747683, 0.747683, centered=(False, False, False))
tri_pts = [(0, 0), (0.498375, 0), (0, 0.498375)]
prism = cq.Workplane('XY').polyline(tri_pts).close().extrude(0.747683, both=False)
result = cq.Compound.makeCompound([cube.val(), prism.val()])
result.exportStl('CTP.stl')