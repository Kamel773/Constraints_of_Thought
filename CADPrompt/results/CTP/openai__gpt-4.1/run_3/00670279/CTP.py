import cadquery as cq
D = 1.5
delta = 0.013033
d = D - 2 * delta
h = 0.26068
# The 'extrude' method uses 'direction' keyword argument, not 'dir'
result = cq.Workplane('XY').circle(D / 2).circle(d / 2).extrude(h, direction=(0, 1, 0))
result.val().exportStl('CTP.stl')