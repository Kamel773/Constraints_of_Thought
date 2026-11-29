import cadquery as cq

# Parameters
dx = 0.75             # Length along X
dy = 0.375            # Width along Y
height = 0.015611     # Extrusion height
hole_diam = 0.09375   # Hole diameter
padding = 0.015625    # Padding from top/right edges

# Base rectangle (centered at (0,0))
result = (
    cq.Workplane('XY')
    .rect(dx, dy)
    .extrude(height)
)

# Calculate hole center position (top right corner)
hole_x = (dx / 2) - padding
hole_y = (dy / 2) - padding
hole_z = height / 2  # Ensure hole is cut through the full height

# Add the hole
result = (
    result.faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .moveTo(hole_x, hole_y)
    .hole(hole_diam)
)

# Export the result as STL
result.val().exportStl('CoT.stl')
