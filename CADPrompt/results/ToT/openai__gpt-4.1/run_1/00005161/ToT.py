import cadquery as cq

# Dimensions
d1 = 0.38527  # diameter of base cylinder
h1 = 0.256849  # height of base cylinder
d2 = 0.256849  # diameter of second cylinder
h2 = 0.493151  # height of second cylinder

# Create the base cylinder
result = cq.Workplane("XY").circle(d1 / 2).extrude(h1)

# Create the second cylinder on the center of the base's top face
result = result.faces("<Z").workplane(centerOption='CenterOfBoundBox').circle(d2 / 2).extrude(h2)

# Export to STL
result.val().exportStl("ToT.stl")