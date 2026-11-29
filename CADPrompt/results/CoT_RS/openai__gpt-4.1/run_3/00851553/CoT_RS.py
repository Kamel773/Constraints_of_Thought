import cadquery as cq

# Parameters
bench_length = 1.05974
bench_width = 0.362338
bench_height = bench_width  # Extrude to the width
cutout_length = 0.954546
cutout_width = 0.261039
cutout_depth = 0.314632
leg_length = 0.041039
leg_width = 0.136796
leg_height = 0.314632
rod_diameter = 0.108522

# Create the outer block (workbench top)
bench = (
    cq.Workplane("XY")
    .rect(bench_length, bench_width)
    .extrude(bench_height)
)

# Hollow out the center
bench = (
    bench
    .faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .rect(cutout_length, cutout_width)
    .cutBlind(-cutout_depth)
)

# Compute leg Y positions (centered left/right on short sides)
leg_y_offset = (bench_width - leg_width) / 2
leg_z = -leg_height  # Legs are attached below the top part

# Left leg position (X)
leg_x_left = -(bench_length / 2) + (leg_length / 2)
# Right leg position (X)
leg_x_right =  (bench_length / 2) - (leg_length / 2)

# Add left leg
left_leg = (
    cq.Workplane("XY")
    .center(leg_x_left, 0)
    .rect(leg_length, leg_width)
    .extrude(leg_height)
    .translate((0, 0, leg_z))
)

# Add right leg
right_leg = (
    cq.Workplane("XY")
    .center(leg_x_right, 0)
    .rect(leg_length, leg_width)
    .extrude(leg_height)
    .translate((0, 0, leg_z))
)

# Combine bench and legs
bench = bench.union(left_leg).union(right_leg)

# Calculate rod parameters
rod_length = abs(leg_x_right - leg_x_left)
rod_y = 0  # Centered in Y
rod_z = leg_z + 0.05 * leg_height  # Near bottom of legs
rod_center = ((leg_x_left + leg_x_right) / 2, rod_y, rod_z)

# Add rod
rod = (
    cq.Workplane("XY")
    .center(rod_center[0], rod_center[1])
    .workplane(offset=rod_center[2])
    .circle(rod_diameter / 2)
    .extrude(rod_length, both=True)
    .translate((0, 0, 0))
    .rotate((0, 0, 0), (0, 1, 0), 90)
)

# Combine rod with bench
result = bench.union(rod)

# Export
result.val().exportStl("CoT_RS.stl")