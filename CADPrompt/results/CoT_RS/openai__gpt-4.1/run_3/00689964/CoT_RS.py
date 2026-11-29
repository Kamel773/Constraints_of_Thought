import cadquery as cq

# Parameters
hex_side = 0.61859
hex_extrude = 0.214286
circle_diameter = 0.321427
circle_radius = circle_diameter / 2
circle_extrude = 0.75025

# Step 1: Draw and extrude the hexagonal head
hex_head = (
    cq.Workplane("XY")
    .polygon(6, 2 * hex_side / (3**0.5))  # side = s, radius = s / cos(pi/6) = s / (sqrt(3)/2) = 2s/sqrt(3)
    .extrude(hex_extrude)
)

# Step 2: Draw the smaller circle centered in the hexagon
bolt = (
    hex_head
    .faces("<Z")
    .workplane(centerOption='CenterOfMass')
    .circle(circle_radius)
    .extrude(circle_extrude)
)

# Step 3: Export to STL
bolt.val().exportStl("CoT_RS.stl")