import cadquery as cq

# === Parameters ===
# Main top
main_length = 1.05974
main_width = 0.362338
main_height = 0.362338

# Inner hollow rectangle (cutout)
inner_length = 0.954546
inner_width = 0.261039
inner_height = 0.314632

# Legs
leg_length = 0.041039
leg_width = 0.136796
leg_height = 0.314632

# Rod
rod_diameter = 0.108522
# The rod length is the distance between left and right leg centers

# === Step 1: Main Top Surface ===
main_top = (
    cq.Workplane("XY")
    .box(main_length, main_width, main_height, centered=(True, True, True))
)

# === Step 2: Hollow out the center ===
inner_cutout = (
    cq.Workplane("XY")
    .box(inner_length, inner_width, inner_height, centered=(True, True, True))
    .translate((0, 0, (main_height - inner_height)/2))
)

workbench = main_top.cut(inner_cutout)

# === Step 3: Add left leg ===
# Position: left edge in X, centered in Y, under main surface in Z
left_leg_x = - (main_length/2) + (leg_length/2)
left_leg_y = 0
left_leg_z = - (main_height/2) - (leg_height/2)

left_leg = (
    cq.Workplane("XY")
    .box(leg_length, leg_width, leg_height, centered=(True, True, True))
    .translate((left_leg_x, left_leg_y, left_leg_z))
)

workbench = workbench.union(left_leg)

# === Step 4: Add right leg ===
right_leg_x = (main_length/2) - (leg_length/2)
right_leg_y = 0
right_leg_z = left_leg_z  # same Z as left leg

right_leg = (
    cq.Workplane("XY")
    .box(leg_length, leg_width, leg_height, centered=(True, True, True))
    .translate((right_leg_x, right_leg_y, right_leg_z))
)

workbench = workbench.union(right_leg)

# === Step 5: Add stabilizing rod between legs ===
# The rod runs along X, from left_leg_x to right_leg_x, at the bottom of the legs.
rod_length = abs(right_leg_x - left_leg_x)
rod_y = 0
rod_z = left_leg_z - (leg_height/2) + (rod_diameter/2)
rod_center_x = (left_leg_x + right_leg_x)/2

# CadQuery's cylinder() does NOT have 'direction' or 'centered' args; instead, orient with rotate if needed.
# So, draw on YZ, extrude along X:
rod = (
    cq.Workplane("YZ")
    .center(rod_y, rod_z)
    .workplane(offset=rod_center_x)
    .circle(rod_diameter/2)
    .extrude(rod_length, both=True)
)

workbench = workbench.union(rod)

# === Export STL ===
workbench.val().exportStl("Const.stl")