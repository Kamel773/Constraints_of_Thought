import cadquery as cq

l = 1.5
w = 0.52105
h = 0.15789
d = (l/2) + (2*0.067116)
r = d/2

# Removed the unsupported 'center' keyword argument
box = cq.Workplane('XY').box(l, w, h)

semi_cut = (
    cq.Workplane('YZ')
    .center(-l/2, 0)
    .moveTo(0, -r)
    .threePointArc((r, 0), (0, r))
    .lineTo(0, -r)
    .close()
    .extrude(w, both=False)
)

result = box.cut(semi_cut)
result.val().exportStl('CTP.stl')