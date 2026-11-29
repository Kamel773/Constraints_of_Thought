import cadquery as cq

# Parameters
hex_side = 0.61859
hex_extrude = 0.214286
shaft_diameter = 0.321427
shaft_extrude = 0.75025

# Step 1: Sketch hexagon for head
# Calculate distance across flats and across corners (not needed, CadQuery uses circumscribed radius)
# Circumscribed radius for regular hexagon: r = side / (2 * sin(pi/6)) = side
hex_radius = hex_side  # CadQuery's polygon uses radius to vertices, which for hexagon = side_length

result = (
    cq.Workplane("XY")
    .polygon(6, 2*hex_radius)
    .extrude(hex_extrude)
)

# Step 3: Sketch circle on top face for shaft
result = (
    result
    .faces("+Z").workplane(centerOption="CenterOfBoundBox")
    .circle(shaft_diameter/2)
    .extrude(shaft_extrude)
)

# Export the result
result.val().exportStl("Const.stl")