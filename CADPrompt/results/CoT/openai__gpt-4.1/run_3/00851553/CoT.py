import cadquery as cq

# Dimensions
bench_length = 1.05974
bench_width = 0.362338
bench_height = bench_width  # 0.362338

cutout_length = 0.954546
cutout_width = 0.261039
cutout_depth = 0.314632

leg_length = 0.041039
leg_width = 0.136796
leg_height = 0.314632

rod_diameter = 0.108522
rod_length = bench_length - 2 * (bench_length/2 - cutout_length/2 - leg_length/2)  # distance between legs

# 1. Create the benchtop (main surface)
bench = (
    cq.Workplane("XY")
    .rect(bench_length, bench_width)
    .extrude(bench_height)
)

# 2. Hollow out the rectangle from the top
bench = (
    bench.faces("<Z")
    .workplane(centerOption='CenterOfMass')
    .rect(cutout_length, cutout_width)
    .extrude(-cutout_depth)
)

# 3. Add the left and right legs
# Calculate X positions for legs: left and right, centered under benchtop
leg_x_offset = (bench_length / 2) - (leg_length / 2)
leg_y_offset = 0  # Centered along Y
leg_z_offset = -leg_height  # Under benchtop

# Left leg
left_leg = (
    cq.Workplane("XY")
    .center(-leg_x_offset, 0)
    .rect(leg_length, leg_width)
    .extrude(leg_height)
    .translate((0, 0, leg_z_offset))
)

# Right leg
right_leg = (
    cq.Workplane("XY")
    .center(leg_x_offset, 0)
    .rect(leg_length, leg_width)
    .extrude(leg_height)
    .translate((0, 0, leg_z_offset))
)

# 4. Add the connecting rod
rod_y = 0  # Centered
rod_z = leg_z_offset + rod_diameter / 2  # Near the bottom of the legs
rod_x1 = -leg_x_offset
rod_x2 = leg_x_offset
rod_length = abs(rod_x2 - rod_x1)
rod_center_x = (rod_x1 + rod_x2) / 2

# CadQuery's extrude does not take axis keyword, use sweep for arbitrary axis extrusion
# We'll extrude in Z, then rotate to X axis, or build on the correct workplane
rod = (
    cq.Workplane("YZ")
    .center(rod_y, rod_z)  # Y is up, Z is right for YZ plane
    .circle(rod_diameter / 2)
    .extrude(rod_length)
    .translate((rod_center_x, 0, 0))
)

# 5. Combine all parts
model = bench.union(left_leg).union(right_leg).union(rod)

# Export
model.val().exportStl("CoT.stl")
