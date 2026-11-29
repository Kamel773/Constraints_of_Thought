import cadquery as cq

# Step 1: Define parameters for the rhombus
d_length = 0.375    # Length of one diagonal
w_length = 0.11438  # Length of the other diagonal
height = 0.75       # Extrusion height

# Step 2: Construct rhombus profile centered at origin in the XY-plane
# The vertices of the rhombus are at (±d_length/2, 0) and (0, ±w_length/2)
rhombus_points = [
    ( d_length/2,    0),
    (       0,  w_length/2),
    (-d_length/2,    0),
    (       0, -w_length/2)
]

# Create a 2D wire from the points and close it into a face
profile = (
    cq.Workplane("XY")
    .polyline(rhombus_points)
    .close()
)

# Step 3: Extrude the profile to the specified height
solid = profile.extrude(height)

# Export the solid to STL
solid.val().exportStl("Const.stl")