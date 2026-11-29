import cadquery as cq
s = 0.32592
h = 0.023387
# The original pts have (s,s+s) which is (s,2s), which creates a non-planar polyline (invalid for 2D polyline)
# Let's create a closed square instead
pts = [
    (0, 0),
    (s, 0),
    (s, s),
    (0, s),
    (0, 0)
]
result = cq.Workplane('XY').polyline(pts).close().extrude(h)
result.val().exportStl('CoV.stl')