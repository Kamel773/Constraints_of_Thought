import cadquery as cq

# Parameters
length = 1.05974
width = 0.362338
depth = width  # 0.362338
inner_length = 0.954546
inner_width = 0.261039
inner_depth = 0.314632
leg_length = 0.041039
leg_width = 0.136796
leg_height = 0.314632
rod_diameter = 0.108522
rod_height = leg_height * 0.25  # place rod near bottom, 1/4 up from bottom

# Step 1: Workbench top (outer box)
workbench = (
    cq.Workplane("XY")
    .box(length, width, depth)
)

# Step 2: Hollow center (cut inner rectangle)
# Position inner cutout centered on XY, depth = inner_depth, starting from top surface
offset_z = (depth - inner_depth) / 2  # so it's flush with top, not bottom
workbench = (
    workbench.cut(
        cq.Workplane("XY")
        .transformed(offset=(0, 0, offset_z))
        .box(inner_length, inner_width, inner_depth)
    )
)

# Step 3: Add legs (left and right)
leg_y = 0  # centered in Y
leg_z = -depth/2 - leg_height/2  # bottom of top surface to top of leg
# X positions:
leg_x_offset = (length/2 - leg_length/2)
left_leg = (
    cq.Workplane("XY")
    .transformed(offset=(-leg_x_offset, leg_y, leg_z))
    .box(leg_length, leg_width, leg_height)
)
right_leg = (
    cq.Workplane("XY")
    .transformed(offset=(leg_x_offset, leg_y, leg_z))
    .box(leg_length, leg_width, leg_height)
)
workbench = workbench.union(left_leg).union(right_leg)

# Step 4: Add connecting rod
# Rod length: distance between inside faces of legs
rod_length = length - leg_length * 2
# Place rod near bottom of legs
rod_z = -depth/2 - leg_height + rod_diameter/2 + rod_height  # rod near bottom
# In CadQuery, cylinder axis is defined by workplane orientation and use of .workplane(offset, origin, etc.)
# By default, cylinder grows along Z axis. To create a horizontal rod along X, we use .workplane and .transformed(rotate)
rod = (
    cq.Workplane("XY")
    .transformed(offset=(0, 0, rod_z), rotate=(0,90,0))  # rotate so cylinder grows along X
    .cylinder(height=rod_length, radius=rod_diameter/2)
)
workbench = workbench.union(rod)

# Export
workbench.val().exportStl("CoT.stl")
