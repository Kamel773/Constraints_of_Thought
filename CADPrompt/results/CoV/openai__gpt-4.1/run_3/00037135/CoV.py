import cadquery as cq

pts = [
    (-0.05430806, 0.05735744),
    (-0.05430806, -0.05851911),
    (-0.04704762, -0.05851911),
    (-0.0383351, -0.00217813),
    (0.00232334, -0.00217813),
    (0.0116167, -0.06200412),
    (0.01742505, -0.06200412),
    (0.01452087, 0.01030982),
    (-0.02875133, 0.01030982),
    (-0.0450147, 0.05735744),
    (-0.05430806, 0.05735744)
]

result = cq.Workplane('XY').polyline(pts).close().extrude(0.1016)
# 'scale' is not a Workplane method -- must operate on the Shape (Solid)
# Let's use result.val().scale(factor)
scaled = result.val().scale(7.38186180173805)
# Now convert back to Workplane for rotate
wp = cq.Workplane('XY').newObject([scaled])
wp = wp.rotate((0,0,0), (1,0,0), -90)
wp = wp.rotate((0,0,0), (0,0,1), -90)
wp.val().exportStl('CoV.stl')