import cadquery as cq

# Parameters
cylinder_diameter = 0.02262
cylinder_radius = cylinder_diameter / 2
cylinder_height = 0.75

hole_diameter = 0.015476
hole_radius = hole_diameter / 2

# Hole positions from respective edges (Z-axis)
hole1_offset_top = 0.004167  # from top
hole2_offset_bottom = 0.123228  # from bottom
hole3_offset_bottom = 0.06399   # from bottom

# Compute absolute Z positions for holes
hole1_center_z = cylinder_height - hole1_offset_top
hole2_center_z = hole2_offset_bottom
hole3_center_z = hole3_offset_bottom

# Create the main cylinder
cylinder = cq.Workplane("XY").circle(cylinder_radius).extrude(cylinder_height)

# Create holes as cylinders along Y axis, centered in X and Z
# For each hole: create a large-enough length to fully cut through the cylinder
hole_length = cylinder_diameter + 0.01  # Extra to ensure through-cut

# Hole 1 (near top)
hole1 = (
    cq.Workplane("XZ")
    .workplane(offset=hole1_center_z)
    .center(0, 0)
    .circle(hole_radius)
    .extrude(hole_length, both=True)
)

# Hole 2 (near bottom)
hole2 = (
    cq.Workplane("XZ")
    .workplane(offset=hole2_center_z)
    .center(0, 0)
    .circle(hole_radius)
    .extrude(hole_length, both=True)
)

# Hole 3 (closer to center, near bottom)
hole3 = (
    cq.Workplane("XZ")
    .workplane(offset=hole3_center_z)
    .center(0, 0)
    .circle(hole_radius)
    .extrude(hole_length, both=True)
)

# Subtract holes from cylinder
result = (
    cylinder
    .cut(hole1)
    .cut(hole2)
    .cut(hole3)
)

# Final orientation: (adjust as required)
# For demonstration, let's rotate so the cylinder's axis is along Z, and origin at base.
# If further orientation or translation is required, adjust here.
# Example: rotate about X by 0 degrees, no translation
final_result = result  # Modify here if orientation/translation is needed

# Export as STL
final_result.val().exportStl("Const.stl")