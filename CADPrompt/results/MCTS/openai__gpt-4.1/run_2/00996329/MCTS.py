import cadquery as cq

# Parameters
width = 0.333333      # width of the "foot" of the L
height = 0.083333     # thickness of the bracket (extrusion)
length = 0.666667     # length of the "upright" of the L
thickness = height    # The L-bracket is extruded by its height
fillet_radius = 0.02  # Fillet radius for smoothing corners

# We'll sketch the L shape on the XY plane, then extrude by 'height'.
# Create the 2D L profile with a single sketch
l_profile = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .lineTo(width, 0)
    .lineTo(width, height)
    .lineTo(height, height)
    .lineTo(height, length)
    .lineTo(0, length)
    .close()
)

# Extrude the 2D profile to 3D
bracket = l_profile.extrude(thickness)

# Add fillets to all edges
bracket = bracket.edges().fillet(fillet_radius)

# Export the result as STL
bracket.val().exportStl("MCTS.stl")