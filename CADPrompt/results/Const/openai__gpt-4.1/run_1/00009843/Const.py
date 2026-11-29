import cadquery as cq
import math

# Step 1: Create the first rectangular base
base_length = 1.40217
base_width = 0.062517
base_height = 0.75

base = (
    cq.Workplane("XY")
    .rect(base_length, base_width)
    .extrude(base_height)
)

# Step 2: Create second rectangle on top, centered
second_length = 1.27174
second_width = 0.103421
second_height = 0.75

second = (
    cq.Workplane("XY")
    .workplane(offset=base_height)
    .rect(second_length, second_width)
    .extrude(second_height)
)

# Step 3: Create an isosceles trapezoid on top of the second rectangle
# Constraints:
#   - base_width = 1.33696
#   - top_width < base_width (let's pick 1.23696)
#   - height = 0.75
#   - angle = 72 deg (each side from vertical)
#   - centered on x axis

trap_base_width = 1.33696
trap_top_width = 1.23696  # slightly smaller
trap_height = 0.75
trap_angle_deg = 72
trap_angle_rad = math.radians(trap_angle_deg)

# The profile will be on XY plane, then extruded in Z
# Let's draw the trapezoid centered on X axis:
trap_y = 0  # Centered on Y axis
trap_profile = (
    cq.Workplane("XY")
    .workplane(offset=base_height + second_height)
    .polyline([
        (-trap_base_width/2, 0),
        (trap_base_width/2, 0),
        (trap_top_width/2, trap_height),
        (-trap_top_width/2, trap_height),
        (-trap_base_width/2, 0),
    ])
    .close()
    .extrude(second_width)
)

# Center the extrusion on the second rectangle in the Y direction
trap_offset_y = (second_width - second_width)/2  # Both are same, so offset is 0
trap_profile = trap_profile.translate((0, 0, 0))  # No translation needed

# Union all parts
result = base.union(second).union(trap_profile)

# Export STL
result.val().exportStl("Const.stl")