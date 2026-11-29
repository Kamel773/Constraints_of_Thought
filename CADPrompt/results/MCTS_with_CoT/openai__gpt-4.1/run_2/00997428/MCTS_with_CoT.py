import cadquery as cq

# Outer cylinder (bucket body)
outer_diameter = 0.503822
outer_radius = outer_diameter / 2
height = 0.75
bucket = cq.Workplane("XY").circle(outer_radius).extrude(height)

# Hollowing (inner cylinder)
inner_diameter = 0.426316
inner_radius = inner_diameter / 2
hollow_depth = 0.710526
# Start on the top face, cut downwards
bucket = bucket.faces(">Z").workplane().circle(inner_radius).cutBlind(-hollow_depth)

# Rod (handle)
rod_diameter = 0.05921
rod_radius = rod_diameter / 2
rod_length = 0.631579
# Position rod: margin from top
top_margin = 0.049342
rod_z = height - top_margin
# Place rod through the X axis
bucket = bucket.union(
    cq.Workplane("XY")
    .workplane(offset=rod_z)
    .center(0, 0)
    .circle(rod_radius)
    .extrude(rod_length, both=True)
    .translate((0, 0, 0))
    .translate((0, 0, 0))
    .translate((0, 0, 0))
    .translate((-rod_length/2, 0, 0))
)

bucket.val().exportStl("MCTS_with_CoT.stl")