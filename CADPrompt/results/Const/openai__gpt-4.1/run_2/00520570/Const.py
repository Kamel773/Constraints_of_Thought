import cadquery as cq

# Step 1-3: Define parameters
bottom_base_length = 0.767871  # meters
top_base_length = 1.04978      # meters
trapezoid_height = 0.576632    # meters
length = 0.012814              # meters (extrusion length)

# Step 4: Create the 2D isosceles trapezoid profile centered at origin
# Coordinates for the trapezoid:
# Bottom base: y = -trapezoid_height/2, width = bottom_base_length
# Top base:    y = +trapezoid_height/2, width = top_base_length
half_bottom = bottom_base_length / 2
half_top = top_base_length / 2
half_height = trapezoid_height / 2

points = [
    (-half_bottom, -half_height),  # left-bottom
    (half_bottom, -half_height),   # right-bottom
    (half_top, half_height),       # right-top
    (-half_top, half_height),      # left-top
]

trapezoid_profile = (
    cq.Workplane("XY")
    .polyline(points)
    .close()
)

# Step 5: Extrude the profile along the desired axis (we'll use the Z axis as the 'length' direction)
trapezoidal_solid = trapezoid_profile.extrude(length, both=True)

# Step 6: Center the 3D solid in all axes
# Since we used both=True in the extrusion and centered the profile, the solid is already centered at the origin.

# Step 7: Rotate the solid if required (for this example, let's assume the length should be along the X axis)
# So, rotate 90 degrees about Y axis to align 'length' along X
trapezoidal_solid = trapezoidal_solid.rotate((0,0,0), (0,1,0), 90)

# Step 8: Apply translation adjustments if needed (none specified, so no translation applied)

# Export to STL
trapezoidal_solid.val().exportStl("Const.stl")