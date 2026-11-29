import cadquery as cq

parallelogram_pts = [(0.6147, 0), (1.500795, 0), (0.886095, 0.354438), (0, 0.354438)]
extrude_height = 0.425326
hole_w = 0.306589
hole_h = 0.25874

# Create the 2D profile and extrude
poly = cq.Workplane('XY').polyline(parallelogram_pts).close()
solid = poly.extrude(extrude_height)

# Calculate centroid (center of parallelogram)
cx = sum([p[0] for p in parallelogram_pts]) / 4
cy = sum([p[1] for p in parallelogram_pts]) / 4

# Center of parallelogram in local shape coordinate system
x_shift = cx - ((max([p[0] for p in parallelogram_pts]) + min([p[0] for p in parallelogram_pts])) / 2)
y_shift = cy - ((max([p[1] for p in parallelogram_pts]) + min([p[1] for p in parallelogram_pts])) / 2)

# Make a hole through the solid at the centroid
result = solid.faces('>Z').workplane(centerOption='CenterOfMass').center(x_shift, y_shift).rect(hole_w, hole_h).cutBlind(-extrude_height)

# Export to STL
result.val().exportStl('CTP.stl')