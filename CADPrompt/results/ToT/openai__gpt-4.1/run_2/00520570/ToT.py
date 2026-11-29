import cadquery as cq

# Dimensions in meters
base_width = 0.767871
# bottom face (y=0 plane)
top_width = 1.04978     # top face (y=height plane)
height = 0.576632
length = 0.012814

# Create the profile of the isosceles trapezoid in the X-Y plane, centered at origin
# Place the base at y = -height/2, the top at y = +height/2
profile = (
    cq.Workplane("XY")
    .polyline([
        (-base_width/2, -height/2),
        (base_width/2, -height/2),
        (top_width/2, height/2),
        (-top_width/2, height/2),
        (-base_width/2, -height/2)
    ])
    .close()
)

# Extrude along Z by 'length', centered
trapezoid = profile.extrude(length, both=True)

# (Optional) Rotate for proper orientation (e.g., rotate so length runs along X, Y, or Z as desired)
# Here, for example, rotate 90 degrees about X to lay the shape in XZ plane if needed:
# trapezoid = trapezoid.rotate((0,0,0), (1,0,0), 90)
#
# (Optional) Additional translations can be applied here:
# trapezoid = trapezoid.translate((dx, dy, dz))

# Export to STL
trapezoid.val().exportStl("ToT.stl")