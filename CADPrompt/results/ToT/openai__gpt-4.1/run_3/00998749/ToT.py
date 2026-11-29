import cadquery as cq

# Box dimensions
base_width = 0.440093
base_height = 0.143395  # Also the base thickness
base_length = 0.721321
wall_outer_width = base_width
wall_outer_length = base_length
wall_inner_width = 0.382387
wall_inner_length = 0.721321
wall_height = 0.131228
fillet_radius = 0.017381

# 1. Create base
box = (
    cq.Workplane('XY')
    .rect(wall_outer_length, wall_outer_width)
    .extrude(base_height)
)

# 2. Create wall sketch on top of base
walls = (
    cq.Workplane('XY')
    .workplane(offset=base_height)
    .rect(wall_outer_length, wall_outer_width)
    .rect(wall_inner_length, wall_inner_width)
    .extrude(wall_height)
)

# 3. Apply fillet (rounded edge) to inside vertical wall corners
# Select the vertical edges at the inner rectangle
# We'll select edges that are 'vertical' and close to the center (inner walls)

# Combine base and walls
result = box.union(walls)

# Fillet inner vertical edges
inner_edges = (
    result.edges('|Z')
    .filter(lambda e: 
        min(wall_inner_length, wall_inner_width)/2 - fillet_radius - 1e-5 < e.Center().toTuple()[0] < min(wall_inner_length, wall_inner_width)/2 + fillet_radius + 1e-5 or
        -min(wall_inner_length, wall_inner_width)/2 - fillet_radius - 1e-5 < e.Center().toTuple()[0] < -min(wall_inner_length, wall_inner_width)/2 + fillet_radius + 1e-5)
)

result = result.edges('|Z').fillet(fillet_radius)

# 4. Translate the box to the required position
translate_x = base_length/2 - 0.030417
translate_y = base_width/2 - 0.030417 + 0.001564
translate_z = (base_height + wall_height)/2
result = result.translate((translate_x, translate_y, translate_z))

# 5. Export as STL
result.val().exportStl("ToT.stl")