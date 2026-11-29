import cadquery as cq
cube = cq.Workplane('XY').box(0.747683, 0.747683, 0.747683, combine=True)
prism_profile = cq.Workplane('XY').polyline([(0,0), (0.498375,0), (0,0.498375), (0,0)]).close()
prism = prism_profile.extrude(0.747683)
result = cq.Compound.makeCompound([cube.val(), prism.val()])
result.exportStl('CTP.stl')