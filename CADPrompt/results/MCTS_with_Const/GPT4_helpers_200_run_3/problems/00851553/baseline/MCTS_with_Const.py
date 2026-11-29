import cadquery as cq

# Main body dimensions
length = 1.05974
width = 0.362338
depth = width  # 0.362338

# Pocket dimensions
pocket_length = 0.954546
pocket_width = 0.261039
pocket_depth = 0.314632

# Leg dimensions
leg_length = 0.041039
leg_width = 0.136796
leg_height = 0.314632

# Rod dimensions
rod_diameter = 0.108522
rod_length = length - 2 * (leg_length / 2)  # Distance between leg centers

# Create main body
result = cq.Workplane("XY").box(length, width, depth, centered=(True, True, False))

# Cut the pocket from the top face
result = result.faces("+Z").workplane(centerOption="CenterOfMass")\
    .rect(pocket_length, pocket_width)\
    .cutBlind(-pocket_depth)

# Y positions for legs (centered on width)
leg_y = 0

# X positions for legs
leg_x_offset = (length / 2) - (leg_length / 2)

# Z position: legs start at bottom of main body
leg_z = -leg_height

# Add left leg
result = result.union(
    cq.Workplane("XY")
    .center(-leg_x_offset, leg_y)
    .box(leg_length, leg_width, leg_height, centered=(True, True, False))
    .translate((0, 0, leg_z))
)

# Add right leg
result = result.union(
    cq.Workplane("XY")
    .center(leg_x_offset, leg_y)
    .box(leg_length, leg_width, leg_height, centered=(True, True, False))
    .translate((0, 0, leg_z))
)

# Rod position: connects legs near bottom, a bit above floor
rod_z = leg_z + rod_diameter / 2 + 0.01  # 0.01 units above very bottom

# Place rod between legs
result = result.union(
    cq.Workplane("XY")
    .workplane(offset=rod_z)
    .center(0, 0)
    .cylinder(rod_length, rod_diameter / 2, centered=(True, True, False))
    .rotate((0, 0, 0), (0, 1, 0), 90)
)

result.val().exportStl("MCTS_with_Const.stl")