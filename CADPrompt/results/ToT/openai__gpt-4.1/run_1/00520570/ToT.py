import cadquery as cq

# Dimensions in meters
base_width = 0.767871
# The bottom (smaller) width
top_width = 1.04978  # The top (larger) width
height = 0.576632
length = 0.012814

# Centered coordinates for the trapezoid profile
# We'll define the 2D profile in the XY plane, then extrude along Z (length)
half_base = base_width / 2
half_top = top_width / 2

# Define the vertices of the trapezoid (counter-clockwise)
trapezoid_points = [
    (-half_base, -height/2),  # Bottom-left
    (half_base, -height/2),   # Bottom-right
    (half_top, height/2),     # Top-right
    (-half_top, height/2)     # Top-left
]

# Create the 2D profile and extrude
result = (
    cq.Workplane("XY")
    .polyline(trapezoid_points)
    .close()
    .extrude(length)
)

# Optional: rotate for proper orientation (e.g., rotate 90 deg around X if needed)
# Here, we'll rotate to make the length along X axis, if that's the intent.
# Adjust rotations as per your requirement.
# For example: result = result.rotate((0,0,0), (1,0,0), 90)

# Optional: translate as specified (here, just centered, no translation)
# If you need to move it, use .translate((x, y, z))

# Export as STL
result.val().exportStl("ToT.stl")