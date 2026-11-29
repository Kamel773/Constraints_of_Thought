import cadquery as cq

# Parameters
dx = 0.74999  # Length
dy = 0.73843  # Width
height = 0.11078  # Extrude height
fillet_radius = 0.038  # Fillet radius

# Create a 2D rounded rectangle (rectangle with filleted corners)
model = (
    cq.Workplane("XY")
    .rect(dx, dy)
    .extrude(height)
    .edges().fillet(fillet_radius)  # Fillet the vertical edges after extruding
)

# Export as STL
model.val().exportStl("CoT_RS.stl")
