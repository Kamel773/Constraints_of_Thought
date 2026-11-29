import cadquery as cq

# Trapezoid parameters (in meters)
base_width = 0.767871
# The 'top' width is the width at the top face
# The 'base' width is the width at the bottom face
top_width = 1.04978
height = 0.576632
length = 0.012814

# Create the 2D trapezoid profile centered at the origin
# We'll define the bottom edge at y = -height/2, the top at y = +height/2
# The 'length' will be extruded along the Z axis

profile = (
    cq.Workplane("XY")
    .polyline([
        (-base_width/2, -height/2),  # Bottom left
        (base_width/2, -height/2),   # Bottom right
        (top_width/2, height/2),     # Top right
        (-top_width/2, height/2),    # Top left
        (-base_width/2, -height/2)   # Close loop
    ])
    .close()
)

# Extrude along Z (length direction, half in -Z, half in +Z to center)
trapezoid = profile.extrude(length, both=True)

# If you need to rotate for proper orientation, e.g. so length is along X, use rotate
# For example, rotate so that length is along X axis:
#trapezoid = trapezoid.rotate((0,0,0), (0,1,0), 90)

# If translation is needed (adjust as specified)
# For example, move the shape along Z by some offset:
#trapezoid = trapezoid.translate((0, 0, offset_z))

# Export as STL
trapezoid.val().exportStl("ToT.stl")