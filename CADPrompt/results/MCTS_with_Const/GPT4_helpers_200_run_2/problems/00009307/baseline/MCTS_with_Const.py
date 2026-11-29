import cadquery as cq
# Table surface dimensions
surface_length = 1.5
surface_width = 0.32143
surface_height = 0.064286
# Leg dimensions
leg_length = 0.064286
leg_width = 0.32143
leg_height = 0.47129
# Leg X positions (1/3 from each end)
leg1_x = -surface_length/2 + surface_length/3 + leg_length/2
leg2_x = surface_length/2 - surface_length/3 - leg_length/2
# Legs are flush with surface sides in Y
leg_y = 0
# Legs start at bottom of table and extend down
leg_z = -surface_height/2 - leg_height/2
# Create table surface
result = cq.Workplane("XY").box(surface_length, surface_width, surface_height)
# Add left leg
result = result.union(
    cq.Workplane("XY").transformed(offset=(leg1_x, leg_y, leg_z)).box(leg_length, leg_width, leg_height)
)
# Add right leg
result = result.union(
    cq.Workplane("XY").transformed(offset=(leg2_x, leg_y, leg_z)).box(leg_length, leg_width, leg_height)
)
result.val().exportStl("MCTS_with_Const.stl")