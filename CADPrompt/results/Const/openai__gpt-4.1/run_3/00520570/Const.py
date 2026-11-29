import cadquery as cq

# Dimensions in meters
bottom_base = 0.767871
top_base = 1.04978
height = 0.576632
length = 0.012814

# Calculate the half-widths for centering
bottom_half = bottom_base / 2.0
top_half = top_base / 2.0

# Define the 2D points of the isosceles trapezoid (centered at origin in XY)
# Bottom base at Y = -height/2, top base at Y = +height/2
points = [
    (-bottom_half, -height/2),  # Bottom left
    (bottom_half, -height/2),   # Bottom right
    (top_half, height/2),       # Top right
    (-top_half, height/2)       # Top left
]

# Build the 2D face
trapezoid_face = cq.Workplane("XY").polyline(points).close().workplane()

# Extrude the 2D face to the specified length in Z, centered at Z=0
trapezoid_solid = trapezoid_face.extrude(length, both=True)

# Export the result
trapezoid_solid.val().exportStl("Const.stl")