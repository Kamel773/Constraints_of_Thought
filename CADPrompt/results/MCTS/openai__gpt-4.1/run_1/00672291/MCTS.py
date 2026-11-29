import cadquery as cq

# Dimensions
total_length = 0.75      # length of main body (horizontal)
vertical_height = 0.3    # height of main body (vertical)
extension_width = 0.15   # width of top extension (horizontal)
extension_height = 0.015 # height of top extension (vertical, same as main body width)
body_thickness = 0.015   # thickness of the bracket (extrude direction)

# Start a workplane on the XY plane
wp = cq.Workplane("XY")

# Define the L-shape profile as a polyline
l_profile = [
    (0, 0),
    (0, vertical_height),
    (extension_width, vertical_height),
    (extension_width, vertical_height - extension_height),
    (total_length, vertical_height - extension_height),
    (total_length, 0),
    (0, 0)
]

# Sketch the L-shape and extrude
bracket = (
    wp.polyline(l_profile)
      .close()
      .extrude(body_thickness)
)

# Optional: add small fillets to external edges (e.g., 0.005 units)
fillet_radius = 0.005
# Select edge selectors as a string, not the result of bracket.edges()!
bracket = bracket.edges("|Z or <Z or >Z").fillet(fillet_radius)

# Export as STL
bracket.val().exportStl("MCTS.stl")