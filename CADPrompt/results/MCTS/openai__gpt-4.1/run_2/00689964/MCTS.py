import cadquery as cq
import math

# Parameters
hex_side = 0.61859  # side length of the hex head
hex_height = 0.214286  # thickness of the hex head
bolt_dia = 0.321427  # diameter of the screw shaft
bolt_len = 0.75025   # length of the screw shaft

# Calculate hex radius (distance from center to vertex)
hex_radius = hex_side / (2 * math.sin(math.pi / 6))  # since sin(30°) = 0.5, so hex_radius = hex_side

# Step 1: Sketch hexagon on XY plane
result = (
    cq.Workplane("XY")
    .polygon(6, 2 * hex_radius)  # CadQuery expects the distance across corners (diameter)
    .extrude(hex_height)
)

# Step 2: Sketch circle on top face, centered
result = (
    result
    .faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .circle(bolt_dia / 2)
    .extrude(bolt_len)
)

# Export as STL
result.val().exportStl("MCTS.stl")