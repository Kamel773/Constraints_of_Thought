import cadquery as cq

# Parameters (in meters)
base_width = 0.767871
# bottom width
top_width = 1.04978
# top width
height = 0.576632
# vertical height (y-direction)
length = 0.012814
# extrusion length (z-direction)

# Create the trapezoid profile on the XY plane, centered at the origin
# Vertices start at bottom left and proceed counterclockwise
p1 = (-base_width / 2, -height / 2)
p2 = (base_width / 2, -height / 2)
p3 = (top_width / 2, height / 2)
p4 = (-top_width / 2, height / 2)

# Build the 2D trapezoid
trapezoid_2d = cq.Workplane("XY") \
    .polyline([p1, p2, p3, p4, p1]) \
    .close()

# Extrude to 3D
trapezoid_3d = trapezoid_2d.extrude(length, both=True)

# If specific rotations or translations are required, apply here
# For demonstration, rotate 90 deg about X to lay flat if needed:
# trapezoid_3d = trapezoid_3d.rotate((0,0,0), (1,0,0), 90)
# Translate if needed:
# trapezoid_3d = trapezoid_3d.translate((dx, dy, dz))

# Save as STL
trapezoid_3d.val().exportStl("CoT_RS.stl")