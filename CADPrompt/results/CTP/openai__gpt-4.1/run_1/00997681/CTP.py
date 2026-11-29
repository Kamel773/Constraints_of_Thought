import cadquery as cq

l = 0.058594
w = 0.75
h = 0.216797
fr = h - 0.1875

# To fillet the edges, select edges after extrude
result = (
    cq.Workplane('XY')
    .rect(w, l)
    .extrude(h)
    .edges()
    .fillet(fr)
)

result.val().exportStl('CTP.stl')