import cadquery as cq

# Parameters
bench_length = 1.05974
bench_width = 0.362338
bench_height = bench_width  # 0.362338

hollow_length = 0.954546
hollow_width = 0.261039
hollow_depth = 0.314632

leg_length = 0.041039
leg_width = 0.136796
leg_height = hollow_depth  # 0.314632

rod_diameter = 0.108522
rod_length = bench_length - 2 * ( (bench_length - leg_length) / 2 )  # Distance between leg centers

# Main upper surface
workbench = (
    cq.Workplane("XY")
    .rect(bench_length, bench_width)
    .extrude(bench_height)
)

# Hollow interior
workbench = (
    workbench.faces("<Z")
    .workplane(centerOption="CenterOfMass")
    .rect(hollow_length, hollow_width)
    .cutBlind(-hollow_depth)
)

# Calculate leg positions (centered on X, offset in Y)
leg_offset_x = (bench_length / 2) - (leg_length / 2)
leg_offset_y = 0  # Centered in Y
leg_z_pos = -bench_height  # Attach to bottom

# Left leg position
left_leg_center = (-leg_offset_x, leg_offset_y)
# Right leg position
right_leg_center = (leg_offset_x, leg_offset_y)

# Add left leg
workbench = (
    workbench.add(
        cq.Workplane("XY")
        .center(*left_leg_center)
        .rect(leg_length, leg_width)
        .extrude(-leg_height)
        .translate((0,0,leg_z_pos))
    )
)

# Add right leg
workbench = (
    workbench.add(
        cq.Workplane("XY")
        .center(*right_leg_center)
        .rect(leg_length, leg_width)
        .extrude(-leg_height)
        .translate((0,0,leg_z_pos))
    )
)

# Add connecting rod
rod_center_z = leg_z_pos - leg_height + (rod_diameter / 2)
rod_length_actual = bench_length - 2 * leg_offset_x
rod = (
    cq.Workplane("XY")
    .center(0, 0)
    .circle(rod_diameter / 2)
    .extrude(rod_length_actual)
    .translate(( -rod_length_actual/2 + left_leg_center[0] + leg_length/2, 0, rod_center_z ))
    .rotate((0,0,0), (0,1,0), 90)  # Align rod along X axis
)

workbench = workbench.add(rod)

# Export as STL
workbench.val().exportStl("MCTS.stl")