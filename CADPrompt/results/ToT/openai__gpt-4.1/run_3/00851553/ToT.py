import cadquery as cq

# Dimensions
bench_length = 1.05974
bench_width = 0.362338
bench_height = bench_width  # Upper part thickness

hollow_length = 0.954546
hollow_width = 0.261039
hollow_depth = 0.314632

leg_length = 0.041039
leg_width = 0.136796
leg_height = 0.314632

rod_diameter = 0.108522
rod_length = bench_length - 2 * (bench_length/2 - hollow_length/2 - leg_length/2)
# But we want the legs on the left and right sides, so calculate positions
leg_offset_x = (bench_length/2 - hollow_length/2 - leg_length/2)
leg_offset_y = 0  # Centered
leg_offset_z = -(bench_height/2 + leg_height/2)

# Create main workbench (outer box)
bench = (
    cq.Workplane("XY")
    .box(bench_length, bench_width, bench_height)
)

# Hollow out the center
hollow = (
    cq.Workplane("XY")
    .box(hollow_length, hollow_width, hollow_depth)
    .translate((0,0, (bench_height - hollow_depth)/2))
)
bench = bench.cut(hollow)

# Create left leg
left_leg = (
    cq.Workplane("XY")
    .box(leg_length, leg_width, leg_height)
    .translate((-leg_offset_x, 0, leg_offset_z))
)

# Create right leg
right_leg = (
    cq.Workplane("XY")
    .box(leg_length, leg_width, leg_height)
    .translate((leg_offset_x, 0, leg_offset_z))
)

# Add legs to the bench
workbench = bench.union(left_leg).union(right_leg)

# Compute rod length (distance between the two legs, center to center)
rod_length = 2 * leg_offset_x

# Rod position: connect bottoms of legs, along X axis
rod_z = leg_offset_z - (leg_height/2) + (rod_diameter/2)
rod = (
    cq.Workplane("XY")
    .cylinder(rod_length, rod_diameter/2)
    .rotate((0,0,0), (0,1,0), 90)  # Align along X
    .translate((0,0, rod_z))
)

# Combine rod with workbench
workbench = workbench.union(rod)

# Export as STL
workbench.val().exportStl("ToT.stl")