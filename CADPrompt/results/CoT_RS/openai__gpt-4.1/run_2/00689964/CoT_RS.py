import cadquery as cq

# Parameters
gap = 0  # No gap between features as per description
hex_side = 0.61859
hex_height = 0.214286
circle_dia = 0.321427
bolt_length = 0.75025

# Create hexagonal head
hex_head = (
    cq.Workplane("XY")
    .polygon(6, 2 * hex_side / (3 ** 0.5))  # Calculate circumscribed diameter from side length
    .extrude(hex_height)
)

# Create cylindrical bolt (centered, starts from hex head top)
bolt = (
    cq.Workplane("XY")
    .circle(circle_dia / 2)
    .extrude(bolt_length)
    .translate((0, 0, hex_height))
)

# Combine head and bolt
screw = hex_head.union(bolt)

# Export as STL
screw.val().exportStl("CoT_RS.stl")