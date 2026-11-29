import cadquery as cq

# Dimensions
bench_length = 1.05974
bench_width = 0.362338
bench_thickness = bench_width  # 0.362338
hole_length = 0.954546
hole_width = 0.261039
hole_depth = 0.314632

leg_length = 0.041039
leg_width = 0.136796
leg_height = 0.314632

rod_diameter = 0.108522
rod_length = bench_length - 2 * (leg_length / 2)  # Distance between leg centers

# Start with the outer bench top
bench = (
    cq.Workplane("XY")
    .rect(bench_length, bench_width)
    .extrude(bench_thickness)
)

# Cut the inner hollow part from the bench
bench = (
    bench.faces("<Z").workplane(centerOption="CenterOfBoundBox")
    .rect(hole_length, hole_width)
    .cutBlind(-hole_depth)
)

# Calculate Y offset for leg positioning (centered along width)
leg_y = 0  # Centered
leg_x_offset = (bench_length / 2) - (leg_length / 2)
bench_bottom_z = 0  # The bottom of the bench is at z=0

# Left leg
left_leg = (
    cq.Workplane("XY")
    .center(-leg_x_offset, leg_y)
    .rect(leg_length, leg_width)
    .extrude(leg_height)
)

# Right leg
right_leg = (
    cq.Workplane("XY")
    .center(leg_x_offset, leg_y)
    .rect(leg_length, leg_width)
    .extrude(leg_height)
)

# Move legs down to be beneath the bench
left_leg = left_leg.translate((0, 0, -leg_height))
right_leg = right_leg.translate((0, 0, -leg_height))

# Combine bench and legs
workbench = bench.union(left_leg).union(right_leg)

# Position the rod near the bottom of the legs (slightly above the ground for clarity)
rod_z = -leg_height + rod_diameter/2 + 0.01  # a small offset from the very bottom

rod = (
    cq.Workplane("XY")
    .center(0, 0)
    .circle(rod_diameter / 2)
    .extrude(rod_length)
)

# The rod is along X, so rotate and position between the legs
rod = rod.translate((0, 0, rod_z))
rod = rod.rotate((0,0,0), (0,0,1), 90)  # Rotate so the rod is along X

# Move the rod so its ends align with the leg centers
rod = rod.translate((0, 0, 0))

# Add the rod to the workbench
workbench = workbench.union(rod)

# Export as STL
workbench.val().exportStl("CoT.stl")