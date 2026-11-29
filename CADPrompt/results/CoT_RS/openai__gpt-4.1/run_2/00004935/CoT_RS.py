import cadquery as cq

# Dimensions
d1 = 1.5          # Diameter of base cylinder
h1 = 0.114796     # Height of base cylinder
d2 = 1.17857      # Diameter of top cylinder
h2 = 0.306123     # Height of top cylinder

# Create base cylinder
base = cq.Workplane("XY").circle(d1/2).extrude(h1)

# Create top cylinder and move it above the base

top = cq.Workplane("XY").circle(d2/2).extrude(h2).translate((0, 0, h1))

# Combine the two cylinders
result = base.union(top)

# Export as STL
result.val().exportStl("CoT_RS.stl")