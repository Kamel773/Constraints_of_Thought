import cadquery as cq

# Dimensions in meters
base_width = 0.767871
# bottom base width
top_width = 1.04978
# top base width
height = 0.576632
length = 0.012814

# Create the 2D isosceles trapezoid profile in the XY plane, centered at (0,0)
# The base (bottom) is at y = -height/2, the top is at y = +height/2
# Points: bottom left, bottom right, top right, top left
pts = [
    (-base_width / 2, -height / 2),  # bottom left
    (base_width / 2, -height / 2),   # bottom right
    (top_width / 2, height / 2),     # top right
    (-top_width / 2, height / 2)     # top left
]

trapezoid_2d = cq.Workplane("XY").polyline(pts).close()

# Extrude the 2D profile along the Z axis by 'length', centered on origin
trapezoid_3d = trapezoid_2d.extrude(length, both=True)

# Optional: Rotate for orientation if needed (not specified exact angles)
# Example: align so that length is along X if required
# trapezoid_3d = trapezoid_3d.rotate((0,0,0), (0,1,0), 90)

# Optional: Apply translation adjustment if required
# Example: move by (dx, dy, dz) -- fill in as needed
# trapezoid_3d = trapezoid_3d.translate((dx, dy, dz))

# Export as STL
trapezoid_3d.val().exportStl("CoT_RS.stl")
