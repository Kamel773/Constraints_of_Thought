import cadquery as cq
import math

# Dimensions for the parts
# First rectangle
rect1_length = 1.40217
rect1_width = 0.062517
rect1_height = 0.75

# Second rectangle, on top of the first
rect2_length = 1.27174
rect2_width = 0.103421
rect2_height = 0.75

# Trapezoid parameters (on top of second)
trap_base = 1.33696  # base (bottom width)
trap_top = trap_base - 0.08  # slightly smaller than base
trap_height = 0.75
trap_angle_deg = 72
trap_angle_rad = math.radians(trap_angle_deg)

# Build the first rectangle
result = (
    cq.Workplane("XY")
    .box(rect1_length, rect1_width, rect1_height, centered=(True, True, False))
)

# Build the second rectangle on top of the first
second_rect_z = rect1_height  # start on top of the first
result = (
    result.union(
        cq.Workplane("XY")
        .transformed(offset=(0, 0, second_rect_z))
        .box(rect2_length, rect2_width, rect2_height, centered=(True, True, False))
    )
)

# Build the isosceles trapezoid on top of the second rectangle
# The trapezoid will be along the X axis, so the base and top widths are along X, the height is along Z
trap_z = rect1_height + rect2_height  # on top of the second rectangle
trap_center_y = 0  # aligned in Y

# Create the trapezoid profile in the XZ plane, then extrude along Y (width is slightly longer than rect2_width)
trap_profile = (
    cq.Workplane("XZ")
    .polyline([
        (-trap_base/2, 0),
        (trap_base/2, 0),
        (trap_top/2, trap_height),
        (-trap_top/2, trap_height),
        (-trap_base/2, 0)
    ])
    .close()
)

# Extrude the trapezoid along Y. We'll make it a bit wider than rect2_width to match the description
trap_width = rect2_width + 0.02  # slightly longer than rect2_width
trapezoid = (
    trap_profile
    .extrude(trap_width, both=False)
    .translate((0, 0, trap_z))
)

result = result.union(trapezoid)

# Export the result
result.val().exportStl("ToT.stl")