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
# The legs are centered at x = +/- leg_x_offset, so rod should span between leg faces:
rod_length = length - leg_length

# Create main body (extruded rectangle)
result = cq.Workplane("XY").box(length, width, depth, centered=(True, True, False))

# Cut the pocket from the top face (centered)
pocket_x = 0
pocket_y = 0
result = result.faces("+Z").workplane(centerOption="CenterOfMass")\
    .rect(pocket_length, pocket_width)\
    .cutBlind(-pocket_depth)

# Leg positions (centered on width)
leg_y = 0
leg_x_offset = (length / 2) - (leg_length / 2)
leg_z = -leg_height  # bottom of body

# Add left leg
left_leg = (
    cq.Workplane("XY")
    .center(-leg_x_offset, leg_y)
    .box(leg_length, leg_width, leg_height, centered=(True, True, False))
    .translate((0, 0, leg_z))
)
result = result.union(left_leg)

# Add right leg
right_leg = (
    cq.Workplane("XY")
    .center(leg_x_offset, leg_y)
    .box(leg_length, leg_width, leg_height, centered=(True, True, False))
    .translate((0, 0, leg_z))
)
result = result.union(right_leg)

# Rod position (z): connect bottom of legs, slightly above very bottom
rod_z = leg_z + rod_diameter / 2 + 0.01  # 0.01 units above bottom
# Rod x: centered
# Rod y: centered

# The rod should extend between the inner faces of the legs
result = result.union(
    cq.Workplane("XY")
    .workplane(offset=rod_z)
    .center(0, 0)
    .cylinder(rod_length, rod_diameter/2, centered=(True, True, False))
    .rotate((0,0,0), (0,1,0), 90)
)

result.val().exportStl("MCTS_with_Const.stl")
