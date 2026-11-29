import cadquery as cq

width = 0.333333
height = 0.083333
length = 0.666667
thickness = 0.083333

# The points must form a continuous, non-intersecting polyline, and the first and last points should not be equal (close() joins them)
points = [
    (0, 0),
    (0, height),
    (thickness, height),
    (thickness, height - thickness),
    (length, height - thickness),
    (length, 0),
]

result = cq.Workplane('XY').polyline(points).close().extrude(width)
result.val().exportStl('CTP.stl')