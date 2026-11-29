import cadquery as cq

l = 1.08869
w = 0.870954
h = 0.108869
fr = 0.217746
hd = 0.195965
hol = 0.228625
hole_cx = hol + hd / 2
hole_cy = w - fr

# vertices() expects a selector string using allowed syntax
# The fillet must be done after a solid exists (i.e., after extrusion)
# So, fillet after extrude, and select vertices on the solid's faces

result = (
    cq.Workplane('XY')
    .rect(l, w)
    .extrude(h)
    .faces('>Z')
    .vertices('>Y and (<X or >X)')
    .fillet(fr)
    .faces('>Z')
    .workplane()
    .center(hole_cx - l/2, hole_cy - w/2)
    .hole(hd)
)

result.val().exportStl('CTP.stl')