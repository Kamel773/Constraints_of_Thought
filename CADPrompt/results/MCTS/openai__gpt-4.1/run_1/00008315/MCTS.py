import cadquery as cq

# Parameters
data_length = 0.75      # X axis
strip_width = 0.0075    # Y axis
strip_height = 0.075    # Z axis

# Create the base rectangle sketch on the XY plane (centered on origin)
result = (
    cq.Workplane("XY")
      .rect(data_length, strip_width, centered=True)
      .extrude(strip_height, both=False)
)

# The extrusion in CadQuery is centered on the starting plane by default. Since the rectangle is centered and extrude is in +Z only, we need to shift to center the prism on the origin:
result = result.translate((0, 0, -strip_height/2))

# Export as STL
result.val().exportStl("MCTS.stl")