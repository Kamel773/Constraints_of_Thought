import cadquery as cq
h_cyl = 0.468766
d_cyl = 1.31858
l_prism = 1.5
w_prism = 0.1875
h_prism = 0.075
cylinder = cq.Workplane('XY').circle(d_cyl/2).extrude(h_cyl)
prism = cq.Workplane('XY').box(l_prism, w_prism, h_prism).translate((0, 0, h_cyl + h_prism/2))
result = cq.Compound.makeCompound([cylinder.val(), prism.val()])
result.exportStl('CTP.stl')