import cadquery as cq

# Parameters
total_thickness = 0.083333  # Height of bracket (thickness of both legs)
vertical_leg_width = 0.333333  # Width of the vertical leg
horizontal_leg_length = 0.666667  # Length of the horizontal leg
leg_thickness = total_thickness  # Both legs are the same thickness

# For the extrusion, choose a reasonable bracket depth (bracket 'thickness'), say 0.083333 (same as height)
bracket_depth = 0.083333

# Sketch the 'L' shape on the XY plane
# The L sits in the first quadrant, with the inside corner at (0,0)
# The vertical leg runs from (0,0) up to (0, vertical_leg_width), right by leg_thickness
# The horizontal leg runs from (0,0) right to (horizontal_leg_length, 0), up by leg_thickness

# Define the 2D L-shape profile
l_shape = (
    cq.Workplane("XY")
    .polyline([
        (0, 0),
        (0, vertical_leg_width),
        (leg_thickness, vertical_leg_width),
        (leg_thickness, leg_thickness),
        (horizontal_leg_length, leg_thickness),
        (horizontal_leg_length, 0),
        (0, 0)
    ])
    .close()
)

# Extrude the profile to create the 3D bracket
bracket = l_shape.extrude(bracket_depth)

# Add fillets to the outer edges (sharp corners)
# We'll fillet all the outer edges; use a small radius
fillet_radius = 0.01
# Select all edges on the outer perimeter
bracket = bracket.edges().fillet(fillet_radius)

# Export as STL
bracket.val().exportStl("MCTS.stl")