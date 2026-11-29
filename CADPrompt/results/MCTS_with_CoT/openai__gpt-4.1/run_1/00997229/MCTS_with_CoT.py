import cadquery as cq

# Parameters
shaft_length = 0.848067
shaft_width = 0.197368
small_end_diam = 0.157782
large_end_diam = 0.196626
hole_diam = 0.094737
thickness = 0.04  # Reasonable wrench thickness

# Calculate positions
half_length = shaft_length / 2
half_width = shaft_width / 2
small_end_center = (-half_length, 0)
large_end_center = (half_length, 0)

# Start sketch
wp = cq.Workplane("XY")

# Draw shaft rectangle
shaft = (
    wp.rect(shaft_length, shaft_width)
)

# Add circles at each end
shaft = (
    shaft
    .moveTo(*small_end_center)
    .circle(small_end_diam / 2)
    .moveTo(*large_end_center)
    .circle(large_end_diam / 2)
)

# Extrude the profile
wrench = shaft.extrude(thickness)

# Drill holes in each end
wrench = (
    wrench
    .faces("<Z")
    .workplane()
    .pushPoints([small_end_center, large_end_center])
    .hole(hole_diam)
)

wrench.val().exportStl("MCTS_with_CoT.stl")