import cadquery as cq

# Parameters (from constraints)
main_length = 1.05974
main_width = 0.362338
main_height = 0.362338

cutout_length = 0.954546
cutout_width = 0.261039
cutout_height = 0.314632

leg_length = 0.041039
leg_width = 0.136796
leg_height = 0.314632

rod_diameter = 0.108522

# Step 1: Main workbench top
main_top = (
    cq.Workplane("XY")
    .rect(main_length, main_width)
    .extrude(main_height)
)

# Step 2: Hollow out the center
main_top = (
    main_top
    .faces("<Z")
    .workplane(centerOption="CenterOfBoundBox")
    .rect(cutout_length, cutout_width)
    .extrude(-cutout_height)
)

# Step 3 & 4: Add left and right legs
# Both legs are centered along the width (front to back)
# Y=0 is the center of the main top
# Leg positions: left leg attached to left side, right leg to right side

# Calculate the X positions of the legs (left and right)
x_left = -0.5 * main_length + 0.5 * leg_length
x_right = 0.5 * main_length - 0.5 * leg_length
z_leg_base = -0.5 * main_height - 0.5 * leg_height  # legs hang below main_top

# Legs are centered in Y (front to back)
y_center = 0.0

leg_left = (
    cq.Workplane("XY")
    .transformed(offset=(x_left, y_center, z_leg_base))
    .box(leg_length, leg_width, leg_height, centered=(True, True, True))
)

leg_right = (
    cq.Workplane("XY")
    .transformed(offset=(x_right, y_center, z_leg_base))
    .box(leg_length, leg_width, leg_height, centered=(True, True, True))
)

# Combine main_top and legs
workbench = main_top.union(leg_left).union(leg_right)

# Step 6: Add cylindrical rod connecting legs at their bottom ends
# The rod runs along X, with its ends at the bottom of each leg, centered in Y
rod_length = abs(x_right - x_left)
rod_z = z_leg_base - 0.5 * leg_height + 0.5 * rod_diameter  # bottom of legs + half rod diameter
rod_y = y_center
rod_x = (x_left + x_right) / 2
rod = (
    cq.Workplane("XY")
    .transformed(offset=(rod_x, rod_y, rod_z))
    .circle(0.5 * rod_diameter)
    .extrude(rod_length, both=True)
)

# Merge rod with assembly
final_model = workbench.union(rod)

# Export
final_model.val().exportStl("Const.stl")