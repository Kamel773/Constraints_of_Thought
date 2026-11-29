import cadquery as cq

# Dimensions in meters
base_width = 0.767871
# Bottom base (y = -height/2)
top_width = 1.04978   # Top base (y = +height/2)
height = 0.576632
length = 0.012814

# Create the profile of the isosceles trapezoid in the XY plane, centered at (0, 0)
h2 = height / 2
bw2 = base_width / 2
tw2 = top_width / 2

# Vertices (counterclockwise starting from bottom left)
points = [
    (-bw2, -h2),  # Bottom left
    (bw2, -h2),   # Bottom right
    (tw2, h2),    # Top right
    (-tw2, h2)    # Top left
]

# Create the 2D profile and extrude along Z
trapezoid = (
    cq.Workplane("XY")
    .polyline(points)
    .close()
    .extrude(length)
)

# Export to STL
trapezoid.val().exportStl("CoT.stl")
