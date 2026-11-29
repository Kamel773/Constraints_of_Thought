import cadquery as cq

# Parameters
base_w = 0.440093
base_h = 0.143395
base_d = 0.143395
wall_outer_w = base_w
wall_outer_h = base_h
wall_inner_w = 0.382387
wall_inner_h = 0.121321
wall_height = 0.131228
fillet_r = 0.017381
trans_x = base_w / 2 - 0.030417
trans_y = base_h / 2 - 0.030417 + 0.001564
trans_z = (base_d + wall_height) / 2

# Base
result = cq.Workplane('XY').rect(base_w, base_h).extrude(base_d)

# Walls (as a hollow frame)
walls_profile = (
    cq.Workplane('XY')
    .rect(wall_outer_w, wall_outer_h)
    .rect(wall_inner_w, wall_inner_h)
    .extrude(wall_height)
)
walls_profile = walls_profile.edges('|Z').fillet(fillet_r)

# Move the walls on top of the base
walls_profile = walls_profile.translate((0, 0, base_d))

# Combine base and walls
result = result.union(walls_profile)

# Final positioning
result = result.translate((trans_x, trans_y, trans_z))

# Export STL
result.val().exportStl('CoV.stl')