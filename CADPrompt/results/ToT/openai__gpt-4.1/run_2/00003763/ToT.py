import cadquery as cq

# Dimensions
h1 = 0.248985  # Height of first cylinder
h2 = 0.220645  # Height of second cylinder
h3 = 0.070261  # Height of third cylinder
d1 = 0.192096  # Diameter of first cylinder
d2 = 0.13302   # Diameter of second cylinder
d3 = 0.250707  # Diameter of third cylinder
cut_d = 0.098666  # Diameter of the cut-out
cut_h = h1 + h2 + h3  # Height of the cut-out

# First cylinder
cyl1 = cq.Workplane("XY").circle(d1/2).extrude(h1)

# Second cylinder, attached to the bottom of the first
cyl2 = cq.Workplane("XY").circle(d2/2).extrude(h2)
cyl2 = cyl2.translate((0,0,-h2))

# Third cylinder, attached to the bottom of the second cylinder
cyl3 = cq.Workplane("XY").circle(d3/2).extrude(h3)
cyl3 = cyl3.translate((0,0,-h2-h3))

# Combine all cylinders
assembly = cyl1.union(cyl2).union(cyl3)

# Cut-out: through the whole assembly, centered
cutout = cq.Workplane("XY").circle(cut_d/2).extrude(cut_h)
cutout = cutout.translate((0,0,-h2-h3))

# Subtract cut-out
final = assembly.cut(cutout)

# Export to STL
final.val().exportStl("ToT.stl")