import cadquery as cq

# Parameters
outer_diameter = 0.503822
outer_radius = outer_diameter / 2
height = 0.75

inner_diameter = 0.426316
inner_radius = inner_diameter / 2
hollow_depth = 0.710526  # How far the hollow goes in

rod_diameter = 0.05921
rod_radius = rod_diameter / 2
rod_length = 0.631579
rod_margin_top = 0.049342  # Margin from top edge

# 1. Create the outer cylinder (bucket)
bucket = cq.Workplane("XY").circle(outer_radius).extrude(height)

# 2. Hollow out the bucket (leave bottom thickness)
bucket = (
    bucket.faces("<Z")  # Select top face
    .workplane()
    .circle(inner_radius)
    .cutBlind(-hollow_depth)  # Negative to go downward
)

# 3. Create the horizontal rod
# The Y (vertical) position from base: height - margin
rod_z = height - rod_margin_top
rod = (
    cq.Workplane("XZ")
    .center(0, rod_z)
    .circle(rod_radius)
    .extrude(rod_length, both=True)  # Both sides from origin
)
# Move rod so it passes through the cylinder's center horizontally, aligned with bucket
rod = rod.translate((0, 0, 0))  # Already at correct Z (Y in XZ plane), X is 0

# 4. Combine bucket and rod
result = bucket.union(rod)

# Export as STL
result.val().exportStl("CoT_RS.stl")
