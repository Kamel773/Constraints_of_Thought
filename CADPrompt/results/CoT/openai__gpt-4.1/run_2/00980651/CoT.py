import cadquery as cq

# Parameters
hex_side = 1.47802
hex_height = 0.5
cyl_diameter = 1.2
cyl_height = 0.25

# Step 1: Create hexagon base
hexagon = (
    cq.Workplane("XY")
    .polygon(6, 2 * hex_side / (3 ** 0.5))  # CQ's polygon uses circumscribed radius, solve for it
    .extrude(hex_height)
)

# Step 2: Create cylinder
cylinder = (
    cq.Workplane("XY")
    .circle(cyl_diameter / 2)
    .extrude(cyl_height)
    .translate((0, 0, hex_height))  # Move cylinder to top of hexagon
)

# Step 3: Combine
result = hexagon.union(cylinder)

# Step 4: Export
result.val().exportStl("CoT.stl")
