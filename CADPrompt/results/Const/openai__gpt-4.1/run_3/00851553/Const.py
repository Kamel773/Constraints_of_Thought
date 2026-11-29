import cadquery as cq

# Step 1: Create the outer rectangular top surface of the workbench
length = 1.05974
width = 0.362338
height = width  # 0.362338

workbench_top = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Step 2: Hollow out the workbench top by cutting a centered rectangular cavity
cavity_length = 0.954546
cavity_width = 0.261039
cavity_depth = 0.314632

# Centered cavity, starting from the top face, going downward
cavity = (
    cq.Workplane("XY")
    .center(0, 0)
    .workplane(offset=height)
    .rect(cavity_length, cavity_width)
    .extrude(-cavity_depth)
)
workbench_top = workbench_top.cut(cavity)

# Step 3 & 4: Create the left and right legs
leg_length = 0.041039
leg_width = 0.136796
leg_height = 0.314632

# Y offset for centering the legs along the width direction
leg_y_offset = 0  # Centered along Y

# X offset for left and right legs
x_leg_offset = (length / 2) - (leg_length / 2)
leg_z_offset = -leg_height  # Attach legs at bottom of main top

def make_leg(x_sign):
    x_pos = x_sign * x_leg_offset
    return (
        cq.Workplane("XY")
        .center(x_pos, leg_y_offset)
        .workplane(offset=leg_z_offset)
        .rect(leg_length, leg_width)
        .extrude(leg_height)
    )

leg_left = make_leg(-1)
leg_right = make_leg(1)

workbench = workbench_top.union(leg_left).union(leg_right)

# Step 5: Add a cylindrical rod between the bottom of the legs
rod_diameter = 0.108522
rod_radius = rod_diameter / 2

# The rod runs along the X axis between the inside faces of the legs
# Find the X positions for the inner faces of the legs
rod_length = 2 * x_leg_offset - leg_length  # From inside left to inside right

# Rod Y position is aligned with legs (y=0), Z is near bottom of legs
rod_center_x = 0
rod_center_y = 0
rod_bottom_z = leg_z_offset + rod_radius + 0.01  # Slightly above the very bottom for aesthetics

# The error was due to the use of the 'direction' keyword argument, which is not supported in CadQuery's Workplane.cylinder().
# Instead, we orient the workplane using .workplane() and .transformed(rotate) then extrude along X, or we simply sweep a circle along a line.
# But for a simple rod along X, we can use .workplane().center(...).workplane(offset=...) then sweep a circle along a line.
# Here we use .transformed(rotate=(0,90,0)) to align along the X axis:
rod = (
    cq.Workplane("XY")
    .center(rod_center_x, rod_center_y)
    .workplane(offset=rod_bottom_z)
    .transformed(rotate=(0,90,0))
    .cylinder(height=rod_length, radius=rod_radius, centered=True)
)

workbench = workbench.union(rod)

# Export the model
workbench.val().exportStl("Const.stl")