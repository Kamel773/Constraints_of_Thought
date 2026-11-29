import cadquery as cq

# Step 1: Draw a regular hexagon with side length 0.61859 and extrude it by 0.214286 units
hex_side = 0.61859
hex_height = 0.214286
hex_obj = (
    cq.Workplane("XY")
    .polygon(6, 2 * hex_side / (3 ** 0.5))  # Circumradius for given side length
    .extrude(hex_height)
)

# Step 2: Draw a circle inside the hexagon (centered), diameter 0.321427 units, extrude outward by 0.75025 units
circle_dia = 0.321427
circle_height = 0.75025
bolt_obj = (
    hex_obj
    .faces(" >Z")
    .workplane(centerOption="CenterOfMass")
    .circle(circle_dia / 2)
    .extrude(circle_height)
)

# Export to STL
bolt_obj.val().exportStl("CoT_RS.stl")