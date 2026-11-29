import cadquery as cq

# Step 1: Create the base square and extrude it
base_length = 0.830095
base_height = 0.1703531
base = cq.Workplane("XY").rect(base_length, base_length).extrude(base_height)

# Step 2: Hollow out the inside by cutting a smaller square from the top, not all the way through
inner_square_length = 0.676879
inner_square_depth = 0.105467
base = (
    base.faces(">Z")
    .workplane()
    .rect(inner_square_length, inner_square_length)
    .cutBlind(-inner_square_depth)
)

# Step 3: Add a small circle at the bottom center, extruded upward
circle_diameter = 0.327945
circle_height = 0.105467
base = (
    base.faces("<Z")
    .workplane(centerOption="CenterOfBoundBox")
    .circle(circle_diameter / 2)
    .extrude(circle_height)
)

# Step 4: Add four smaller circles on the top, near each corner
small_circle_diameter = 0.25606
small_circle_height = 0.094448
# Calculate the offset from the center to locate circles near corners, i.e., half the base length minus a margin
margin = 0.095  # Chosen so circles are clearly near but not at the edge
offset = (base_length / 2) - (small_circle_diameter / 2) - margin
positions = [
    (offset, offset),
    (-offset, offset),
    (-offset, -offset),
    (offset, -offset)
]

for x, y in positions:
    base = (
        base.faces(">Z")
        .workplane()
        .center(x, y)
        .circle(small_circle_diameter / 2)
        .extrude(small_circle_height)
    )

# Export to STL
base.val().exportStl("CoT.stl")