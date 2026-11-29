import cadquery as cq

# Step 1: Define parameters
base_length = 1.49593
top_length = 0.910569
trapezoid_height = 0.382114
center_x = 0.026423
center_y = 0.0  # Centered along y
prism_width = 0.589754

# Step 2: Calculate the four vertices of the trapezoid, centered and shifted
# Trapezoid is horizontally aligned, base at bottom, top at top
# Centered at (center_x, center_y)
half_base = base_length / 2.0
half_top = top_length / 2.0
half_height = trapezoid_height / 2.0

# Bottom base (y = -half_height)
p1 = (center_x - half_base, center_y - half_height)
p2 = (center_x + half_base, center_y - half_height)
# Top base (y = +half_height)
p3 = (center_x + half_top, center_y + half_height)
p4 = (center_x - half_top, center_y + half_height)

# Step 3: Build the 2D face
profile = (
    cq.Workplane("XY")
    .polyline([p1, p2, p3, p4, p1])
    .close()
)

# Step 4: Extrude symmetrically along Z
result = profile.extrude(prism_width / 2.0, both=True)

# Export the result
result.val().exportStl("Const.stl")