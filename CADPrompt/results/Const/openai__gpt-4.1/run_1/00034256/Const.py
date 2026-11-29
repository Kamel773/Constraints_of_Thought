import cadquery as cq

# Parameters
base_length = 0.75  # Length of the U base
u_width = 0.3       # Total width between the outside faces of U arms
arm_thickness = 0.075  # Wall thickness for arms and base (choose reasonable value)
closing_extra = 0.45   # How much wider the closing rectangle is than the U's width
base_height = 0.15     # Height of the base
arm_total_height = 0.45  # Total height of the arms (from bottom)
arm_extension = arm_total_height - base_height  # How much to extrude the arms/closing beyond base

# Derived
closing_rect_width = u_width + closing_extra
closing_rect_height = arm_thickness
inner_gap = u_width - 2*arm_thickness

# Step 1: Sketch U-shaped base as WIRE, then extrude
base_profile = (
    cq.Workplane("XY")
    .rect(base_length, u_width)
    .rect(base_length - 2*arm_thickness, inner_gap)
    .wire()
    .toPending()
)
solid_base = base_profile.extrude(base_height)

# Step 2: At open end, add closing rectangle (sketched above the base)
closing_rect_center_x = base_length / 2 + closing_rect_height / 2  # Just outside the U arms
closing_rect = (
    cq.Workplane("XY")
    .workplane(offset=base_height)
    .center(closing_rect_center_x, 0)
    .rect(closing_rect_height, closing_rect_width)
    .extrude(arm_extension)
)
# Step 3: Arms - left and right arms as rectangles extruded above the base
left_arm = (
    cq.Workplane("XY")
    .workplane(offset=base_height)
    .center(-base_length/2 + arm_thickness/2, 0)
    .rect(arm_thickness, u_width)
    .extrude(arm_extension)
)
right_arm = (
    cq.Workplane("XY")
    .workplane(offset=base_height)
    .center(base_length/2 - arm_thickness/2, 0)
    .rect(arm_thickness, u_width)
    .extrude(arm_extension)
)

# Step 4: Combine solids
result = solid_base.union(left_arm).union(right_arm).union(closing_rect)

# Export
result.val().exportStl("Const.stl")