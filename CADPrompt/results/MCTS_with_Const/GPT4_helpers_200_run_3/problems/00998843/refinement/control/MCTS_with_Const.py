import cadquery as cq

# Dimensions
base_length = 0.5
base_width = 0.75
base_height = 0.15
upper_length = 0.5
upper_width = 0.35
upper_height = 0.15
hole_diameter = 0.2
total_height = base_height + upper_height

# Volumes for centroid calculation
Vb = base_length * base_width * base_height
Vu = upper_length * upper_width * upper_height
# Z centroid: base from 0..0.15, upper from 0.15..0.3
cz = (Vb * (base_height/2) + Vu * (base_height + upper_height/2)) / (Vb + Vu)
# Y centroid: base centered at 0, upper block centered at (base_width/2 - upper_width/2)
cy = (Vb * 0 + Vu * (base_width/2 - upper_width/2)) / (Vb + Vu)

# Build base
result = cq.Workplane("XY").box(base_length, base_width, base_height)

# Build upper block (sits at +Y end of base, sharing X extents)
upper_y = (base_width - upper_width) / 2  # shift in +Y
upper_z = base_height / 2 + upper_height / 2  # on top of base
result = result.union(
    cq.Workplane("XY").transformed(offset=(0, upper_y, upper_z)).box(upper_length, upper_width, upper_height)
)

# Drill the hole: centered in X, centered in upper block in Y, through both blocks
top_of_upper_block_z = base_height + upper_height / 2
hole_y = base_width/2 - upper_width/2  # center of upper block in Y
result = result.faces("<Z").workplane(origin=(0, hole_y, 0)).hole(hole_diameter, total_height)

# Center model at origin
result = result.translate((0, -cy, -cz))

result.val().exportStl("MCTS_with_Const.stl")
