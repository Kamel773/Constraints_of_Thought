import cadquery as cq

# Parameters
outer_diameter = 0.503822
outer_radius = outer_diameter / 2
height = 0.75

inner_diameter = 0.426316
inner_radius = inner_diameter / 2
inner_depth = 0.710526  # Amount to hollow out downward

rod_diameter = 0.05921
rod_radius = rod_diameter / 2
rod_length = 0.631579  # Slightly longer than outer diameter
rod_margin_top = 0.049342  # Margin from top edge

# 1. Create outer cylinder (bucket body)
bucket = (
    cq.Workplane("XY")
    .circle(outer_radius)
    .extrude(height)
)

# 2. Hollow the cylinder (bucket cavity), not going all the way through
bucket = (
    bucket
    .faces("<Z")  # Select top face
    .workplane()
    .circle(inner_radius)
    .cutBlind(-inner_depth)  # Negative to extrude downward
)

# 3. Create the horizontal rod (handle or bar)
# The rod passes through both sides, near the top
rod_y_pos = height - rod_margin_top  # Z position from base
rod = (
    cq.Workplane("YZ")
    .workplane(offset=rod_y_pos)
    .center(0, 0)
    .circle(rod_radius)
    .extrude(rod_length, both=True)
)

# Center the rod on the bucket and assemble
rod = rod.translate((0, 0, 0))  # Already centered

# Combine bucket and rod
assembly = bucket.union(rod)

# Export
assembly.val().exportStl("CoT_RS.stl")
