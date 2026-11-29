import cadquery as cq

# Pentagon-like base profile vertices
length = 0.725228
height = 0.103604
# Calculate positions per description
v0 = (0, 0)
v1 = (length, 0)
v2 = (0.932436, length/4 + 0.0155)
v3 = (1.05676, length/2)
v4 = (0.932436, length - (length/4 + 0.0155))
v5 = (length, length)
v6 = (0, length)
vertices = [v0, v1, v2, v3, v4, v5, v6, v0]

# Draw closed polyline for base profile
wp = cq.Workplane("XY").polyline(vertices).close()

# Extrude to specified height
solid = wp.extrude(height)

# Translate so base lies on XY plane (already so), align as needed (no further info, so no rotation)
# Center the object in X and Y for canonical orientation
# Find centroid in X and Y
xs = [v[0] for v in vertices[:-1]]
ys = [v[1] for v in vertices[:-1]]
xmin, xmax = min(xs), max(xs)
ymin, ymax = min(ys), max(ys)
xcenter = (xmin + xmax) / 2
ycenter = (ymin + ymax) / 2
solid = solid.translate((-xcenter, -ycenter, 0))

solid.val().exportStl("MCTS_with_CoT.stl")