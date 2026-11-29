import cadquery as cq

# Workbench top parameters
length = 1.05974
width = 0.362338
depth = width  # 0.362338 units

# Cutout (hollow) parameters
cutout_length = 0.954546
cutout_width = 0.261039
cutout_depth = 0.314632

# Leg parameters
leg_length = 0.041039
leg_width = 0.136796
leg_height = cutout_depth  # 0.314632 units

# Rod parameters
d_rod = 0.108522  # diameter
rod_height_from_base = 0.02  # Place rod slightly above leg bottom

# Start with the main workbench top
workbench = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(depth)
)

# Cut hollow from the top face
workbench = (
    workbench.faces("<Z").workplane(centerOption="CenterOfMass")
    .rect(cutout_length, cutout_width)
    .extrude(-cutout_depth)
)

# Compute leg positions (left and right)
leg_offset_x = (length / 2) - (leg_length / 2)
leg_center_y = 0  # centered along Y
leg_bottom_z = -depth  # bottom of the workbench

# Add left leg
left_leg = (
    cq.Workplane("XY")
    .center(-leg_offset_x, leg_center_y)
    .rect(leg_length, leg_width)
    .extrude(-leg_height)
)

# Add right leg
right_leg = (
    cq.Workplane("XY")
    .center(leg_offset_x, leg_center_y)
    .rect(leg_length, leg_width)
    .extrude(-leg_height)
)

# Move legs to correct Z position
left_leg = left_leg.translate((0, 0, leg_bottom_z))
right_leg = right_leg.translate((0, 0, leg_bottom_z))

# Add legs to workbench
workbench = workbench.union(left_leg).union(right_leg)

# Compute rod position and length
rod_length = length - 2*leg_offset_x  # distance between leg centers
rod_z = leg_bottom_z - leg_height + rod_height_from_base + (d_rod/2)
rod_y = 0

rod = (
    cq.Workplane("XY")
    .center(0, rod_y)
    .circle(d_rod/2)
    .extrude(rod_length)
    .translate((0, 0, rod_z))
    .rotate((0,0,0), (0,1,0), 90)
)

# Move rod between the legs
rod_center_x = 0
rod_center_y = 0
rod = rod.translate((0, 0, 0))

# Add rod to assembly
workbench = workbench.union(rod)

# Export as STL
workbench.val().exportStl("CoT_RS.stl")
