import cadquery as cq

# Parameters
hex_side = 0.61859
hex_height = 0.214286
bolt_diameter = 0.321427
bolt_height = 0.75025

# Create the hexagonal head
hex_head = (
    cq.Workplane("XY")
    .polygon(6, 2 * hex_side / (3 ** 0.5))  # polygon inscribed in circle, side = s => radius = s/(sin(pi/6)) = s/(1/2) = 2s, but for circumscribed, radius = s/(2*sin(pi/n))
    .extrude(hex_height)
)

# Add the bolt shaft (circle inside hex)
bolt = (
    cq.Workplane("XY")
    .circle(bolt_diameter / 2)
    .extrude(bolt_height)
)

# Combine head and shaft
screw = hex_head.union(bolt)

# Export as STL
screw.val().exportStl("CoT.stl")