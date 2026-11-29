import cadquery as cq

l = 0.058594
w = 0.75
h = 0.216797
fr = h - 0.1875
pts = [(-l/2, -w/2), (l/2, -w/2), (l/2, w/2), (-l/2, w/2)]

# Create the 2D profile, close the wire
wp = cq.Workplane('XY').polyline(pts).close()
# Extrude to 3D
solid = wp.extrude(h)
# Select the vertices where X is approximately -0.5*l (with tolerance) and fillet
# The correct selector syntax is '<X' + value + '>' without a negative sign inside the braces
vertices_to_fillet = solid.vertices("<X{:.6f}>".format(-0.5*l))
result = vertices_to_fillet.fillet(fr)
# Export to STL
result.val().exportStl('CTP.stl')