import cadquery as cq

# Step 1: Create a hexagon with 6 sides and side length 1.47802 units, extrude to height 0.5 units
side_length = 1.47802
hex_height = 0.5

# The distance from center to a vertex (radius) for a regular hexagon is equal to the side length
hex_radius = side_length

hex_solid = (
    cq.Workplane('XY')
    .polygon(6, 2 * hex_radius * (3**0.5)/3)  # Circumradius = side / (2*sin(pi/6)) = side/0.5 = 2*side (but CadQuery expects the distance across flats)
    .extrude(hex_height)
)

# Step 2: Create a cylinder with diameter 1.2 units, height 0.25 units
cyl_diameter = 1.2
cyl_height = 0.25

cylinder = (
    cq.Workplane('XY')
    .circle(cyl_diameter / 2)
    .extrude(cyl_height)
)

# Step 3: Place the cylinder on top of the hexagon
# The cylinder should sit so its base is flush with the top of the hexagon
# So translate the cylinder by (0, 0, hex_height)
assembled = hex_solid.union(cylinder.translate((0, 0, hex_height)))

# Step 4: Export
assembled.val().exportStl("CoT_RS.stl")