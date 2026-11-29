import cadquery as cq
import math

d = 0.375
h = 0.691189
sl = 0.208765
r = d/2

# Step 1: make cylinder
cyl = cq.Workplane('XY').circle(r).extrude(h)

# Step 2: build the cutting prism (wedge)
# Points for the triangle face (in X,Z plane):
pts = [ (r,0,0), (r-sl,0,h), (-r,0,0) ]
# The 'XZ' workplane has (x, z), so map points:
triangle_2d = [ (p[0], p[2]) for p in pts ]

# Build prism in y from -1 to +1 to cover the cylinder entirely
cut_prism = cq.Workplane('XZ').polyline(triangle_2d).close().extrude(2, both=True)

# Intersect the cylinder with the wedge (prism)
result = cyl.intersect(cut_prism)

# Export STL
result.val().exportStl('CTP.stl')