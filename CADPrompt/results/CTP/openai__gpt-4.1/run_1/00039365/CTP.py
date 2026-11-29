import cadquery as cq
parallelogram_pts = [(0.6147,0), (1.500795,0), (0.886095,0.354438), (0,0.354438)]
h = 0.425326
sw = 0.306589
sh = 0.25874

poly = cq.Workplane('XY').polyline(parallelogram_pts).close()
solid = poly.extrude(h)

# Find centroid (mean of points)
cx = sum(p[0] for p in parallelogram_pts) / 4
cy = sum(p[1] for p in parallelogram_pts) / 4

# Cut rectangle hole at centroid from the top face, down through full height
hole = solid.faces('>Z').workplane(centerOption='CenterOfMass').center(0, 0).rect(sw, sh).cutBlind(-h)

result = hole
result.val().exportStl('CTP.stl')