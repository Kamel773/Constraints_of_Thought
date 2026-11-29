import cadquery as cq

length = 0.75
width = 0.042
height = 0.0018
sq1 = 0.021
sq2 = 0.0192
depth = 0.84

# All points must be 2-tuples (XY plane) for CadQuery polyline, or if using 3D, z=0
# CadQuery expects consecutive unique points for a valid wire!
# Remove consecutive duplicates and ensure the shape's outline is a valid, non-self-intersecting loop
pts = [
    (0, 0),
    (length, 0),
    (length, height),
    (length, height + sq1),
    (length - sq2, height + sq1),
    (length - sq2, height + sq1 + sq2),
    (length, height + sq1 + sq2),
    (length, height + sq1),
    (length, 0),
    (0, 0)
]

result = cq.Workplane('XY').polyline(pts).close().extrude(depth)
result.val().exportStl('CoV.stl')