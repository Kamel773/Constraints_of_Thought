import cadquery as cq

# Parameters
hex_side = 0.61859
hex_height = 0.214286
bolt_diameter = 0.321427
bolt_height = 0.75025

# Start a new workplane
result = (
    cq.Workplane("XY")
    # 1. Sketch regular hexagon
    .polygon(6, 2 * hex_side / (3**0.5))  # Calculate circumscribed diameter from side length
    # 2. Extrude hexagon to form the head
    .extrude(hex_height)
    # 3. On the top face, sketch circle and extrude for the bolt shaft
    .faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .circle(bolt_diameter / 2)
    .extrude(bolt_height)
)

# Export to STL
result.val().exportStl("MCTS.stl")