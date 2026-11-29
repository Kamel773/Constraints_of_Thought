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
rod_length = bench_length - 2 * (leg_length / 2)
# Place legs with their center offset from the edge by half their length
leg_x_offset = (bench_length / 2) - (leg_length / 2)
leg_y_offset = 0  # Legs are centered along Y
leg_z_offset = -bench_height / 2 - leg_height / 2  # Attach to bottom of bench

# Create the bench top (hollowed)
bench = (
    cq.Workplane("XY")
      .box(bench_length, bench_width, bench_height)
)
# Hollow out the center
bench = (
    bench.faces("<Z")  # Select bottom face
    .workplane(centerOption="CenterOfMass")
    .rect(cutout_length, cutout_width)
    .cutBlind(-cutout_depth)
)

# Left leg
left_leg = (
    cq.Workplane("XY")
      .box(leg_length, leg_width, leg_height)
      .translate(( -leg_x_offset, leg_y_offset, leg_z_offset ))
)
# Right leg
right_leg = (
    cq.Workplane("XY")
      .box(leg_length, leg_width, leg_height)
      .translate(( leg_x_offset, leg_y_offset, leg_z_offset ))
)

# Rod: from bottom of left leg to right leg
rod_z = -bench_height / 2 - leg_height + rod_diameter / 2  # Near bottom of legs
rod = (
    cq.Workplane("XY")
    .center(0, 0)
    .workplane(offset=rod_z)
    .circle(rod_diameter/2)
    .extrude(rod_length)
    .translate((0, 0, 0))
    .translate((0, 0, 0))
    .translate((0, 0, 0))
    .translate((0, 0, 0))
    .translate((0, 0, 0))
    .translate((0, 0, 0))
    .translate((0, 0, 0))
    .translate((0, 0, 0))
    .translate((0, 0, 0))
    .translate((0, 0, 0))
    .translate((-rod_length/2, 0, 0))
)

# Assemble all parts
result = bench.union(left_leg).union(right_leg).union(rod)

# Export as STL
result.val().exportStl("CoT_RS.stl")