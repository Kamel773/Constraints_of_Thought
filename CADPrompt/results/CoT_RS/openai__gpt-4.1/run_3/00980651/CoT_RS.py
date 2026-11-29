import cadquery as cq

# Parameters
hex_side = 1.47802
hex_height = 0.5
cyl_diameter = 1.2
cyl_height = 0.25

# Step 1: Create hexagon base
hexagon = (
    cq.Workplane("XY")
    .polygon(6, 2 * hex_side / (3 ** 0.5))  # Polygon inscribed diameter
    .extrude(hex_height)
)

# Step 2: Create cylinder
cylinder = (
    cq.Workplane("XY")
    .circle(cyl_diameter / 2)
    .extrude(cyl_height)
)

# Step 3: Position cylinder on top of hexagon
# The top of the hexagon is at z = hex_height
# The bottom of the cylinder should be at z = hex_height
# So, move the cylinder up by hex_height
cylinder = cylinder.translate((0, 0, hex_height))

# Step 4: Combine both solids
result = hexagon.union(cylinder)

# Export as STL
result.val().exportStl("CoT_RS.stl")
