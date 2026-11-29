import cadquery as cq

# Parameters
hex_side = 0.61859
hex_extrude = 0.214286
circle_diameter = 0.321427
circle_extrude = 0.75025

# Step 1: Create the hexagonal head
hex_head = (
    cq.Workplane("XY")
    .polygon(6, 2 * hex_side / (3**0.5))  # Calculate across-flats diameter
    .extrude(hex_extrude)
)

# Step 2: Draw a circle centered inside the hexagon and extrude it
bolt = (
    hex_head
    .faces(" >Z")
    .workplane()
    .circle(circle_diameter / 2)
    .extrude(circle_extrude)
)

# Export as STL
bolt.val().exportStl("CoT.stl")