import cadquery as cq

base_width = 0.440093
base_height = 0.143395
base_depth = 0.143395
outer_wall_width = base_width
outer_wall_height = base_height
inner_wall_width = 0.382387
inner_wall_height = 0.0721321  # Fixed: originally 0.721321 which is > outer_wall_height
wall_height = 0.131228
corner_radius = 0.017381

translate_x = (outer_wall_width / 2) - 0.030417
translate_y = (outer_wall_height / 2) - 0.030417 + 0.001564
translate_z = (base_depth + wall_height) / 2

# Base solid
base = cq.Workplane('XY').rect(base_width, base_height).extrude(base_depth)

# Outer wall with filleted corners
outer_wall = (
    cq.Workplane('XY')
    .rect(outer_wall_width, outer_wall_height)
    .extrude(wall_height)
    .edges().fillet(corner_radius)
)

# Inner wall for cut (also filleted corners)
inner_wall = (
    cq.Workplane('XY')
    .rect(inner_wall_width, inner_wall_height)
    .extrude(wall_height)
    .edges().fillet(corner_radius)
)

# Subtract inner from outer to get hollow wall
walls = outer_wall.cut(inner_wall)

# Combine base and walls
result = base.union(walls.translate((0, 0, base_depth)))
result = result.translate((translate_x, translate_y, translate_z))

result.val().exportStl('CTP.stl')