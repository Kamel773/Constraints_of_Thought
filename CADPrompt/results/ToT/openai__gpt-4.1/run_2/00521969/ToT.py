import cadquery as cq

# Parameters
dx = 0.74999

dy = 0.73843
height = 0.11078
fillet_radius = 0.038
corner_radius = min(dx, dy) * 0.2  # set a reasonable corner radius, can be adjusted

# Create rounded rectangle and extrude
result = (
    cq.Workplane("XY")
    .rect(dx, dy, forConstruction=False)
    .vertices()
    .fillet(corner_radius)
    .extrude(height)
    .edges().fillet(fillet_radius)
)

# Export to STL
result.val().exportStl("ToT.stl")