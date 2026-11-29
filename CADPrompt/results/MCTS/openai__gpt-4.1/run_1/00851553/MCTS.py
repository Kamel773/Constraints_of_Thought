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
leg_height = 0.314632

rod_diameter = 0.108522  # slightly less than leg width
# Rod length: distance between the inner faces of the legs
rod_length = bench_length - 2 * (leg_length / 2)

# Build the workbench top
bench = (
    cq.Workplane("XY")
    .rect(bench_length, bench_width)
    .extrude(bench_height)
)

# Hollow out the top: cut a centered rectangle from the top face
top_hollow = (
    cq.Workplane("XY")
    .rect(hollow_length, hollow_width)
    .extrude(hollow_depth)
)
bench = bench.cut(
    top_hollow.translate((0, 0, bench_height - hollow_depth))
)

# Positions for the legs (centered at left and right ends, on underside)
leg_y = 0  # Centered along width
top_z = 0  # Bench starts at z=0
leg_z = -leg_height  # Legs hang below the bench

# X positions for left and right legs
leg_x_offset = (bench_length / 2) - (leg_length / 2)
left_leg_center = (-leg_x_offset, leg_y, leg_z + leg_height / 2)
right_leg_center = (leg_x_offset, leg_y, leg_z + leg_height / 2)

# Create left leg
left_leg = (
    cq.Workplane("XY")
    .rect(leg_length, leg_width)
    .extrude(leg_height)
    .translate(left_leg_center)
)
# Create right leg
right_leg = (
    cq.Workplane("XY")
    .rect(leg_length, leg_width)
    .extrude(leg_height)
    .translate(right_leg_center)
)
# Add legs to bench
bench = bench.union(left_leg).union(right_leg)

# Add the rod connecting the bottoms of the legs
rod_z = leg_z + rod_diameter/2  # At the bottom of the legs
rod_y = 0
rod_x1 = left_leg_center[0]
rod_x2 = right_leg_center[0]

# The rod is placed between the legs, from left to right
rod_center = (0, rod_y, rod_z)
rod = (
    cq.Workplane("XZ")
    .center(0, rod_z)
    .circle(rod_diameter/2)
    .extrude(rod_length)
    .translate((0, 0, 0))
    .rotate((0, 0, 0), (0, 1, 0), 90)  # align along X
    .translate((0, 0, 0))
)
bench = bench.union(rod)

# Export as STL
bench.val().exportStl("MCTS.stl")