import cadquery as cq

# Dimensions
d_base = 1.5
h_base = 0.114796
d_top = 1.17857
h_top = 0.306123

# Create base cylinder
base = cq.Workplane("XY").circle(d_base/2).extrude(h_base)

# Create top cylinder and position it

top = (
    cq.Workplane("XY")
    .circle(d_top/2)
    .extrude(h_top)
    .translate((0, 0, h_base))
)

# Combine both cylinders
result = base.union(top)

# Export as STL
result.val().exportStl("ToT.stl")