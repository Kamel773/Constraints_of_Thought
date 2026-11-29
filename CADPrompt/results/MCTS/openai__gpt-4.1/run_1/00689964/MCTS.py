import cadquery as cq

# Parameters
hex_side = 0.61859           # Side length of the hex head
hex_height = 0.214286        # Height of hex head
shaft_diameter = 0.321427    # Diameter of screw shaft
shaft_length = 0.75025       # Length of screw shaft

# Calculate hexagon radius (distance from center to a corner)
# For a regular hexagon: radius = side length
hex_radius = hex_side

# 1. Sketch hexagon and extrude for screw head
screw = (
    cq.Workplane("XY")
    .polygon(6, 2*hex_radius * (3**0.5)/3)  # CQ's .polygon expects 'circumradius', but here we want side length
    .extrude(hex_height)
)

# 2. Sketch circle for shaft on top of hex head, extrude upward
screw = (
    screw.faces("+Z")
    .workplane(centerOption='CenterOfBoundBox')
    .circle(shaft_diameter / 2)
    .extrude(shaft_length)
)

# Export as STL
screw.val().exportStl("MCTS.stl")