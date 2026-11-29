import cadquery as cq

base_length = 0.5
base_width = 0.75
base_height = 0.15
upper_length = 0.5
upper_width = 0.35
upper_height = 0.15
hole_diameter = 0.2
total_height = base_height + upper_height

# Calculate volumes
Vb = base_length * base_width * base_height
Vu = upper_length * upper_width * upper_height
# Centroids
zb = base_height / 2
zu = base_height + upper_height / 2
yb = 0
yu = (base_width / 2) - (upper_width / 2)
cz = (Vb * zb + Vu * zu) / (Vb + Vu)
cy = (Vb * yb + Vu * yu) / (Vb + Vu)

# Create base
result = cq.Workplane("XY").box(base_length, base_width, base_height)

# Add upper tier, positioned at one end (positive Y)
result = result.union(
    cq.Workplane("XY")
    .transformed(offset=(0, (base_width - upper_width) / 2, base_height / 2 + upper_height / 2))
    .box(upper_length, upper_width, upper_height)
)

# Drill hole through the center of the upper block, all the way through
hole_center_y = (base_width / 2) - (upper_width / 2)
hole_depth = total_height
result = result.faces(">Z").workplane(origin=(0, hole_center_y, total_height)).hole(hole_diameter, hole_depth)

# Translate so geometric center is at the origin
result = result.translate((0, -cy, -cz))

result.val().exportStl("MCTS_with_Const.stl")
