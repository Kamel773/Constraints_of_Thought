import cadquery as cq

base_length = 0.75
base_width = 0.3
base_height = 0.15
wall_thickness = 0.075
arm_height = 0.3
total_height = 0.45
top_bar_width = base_width + 0.45
top_bar_thickness = wall_thickness

# Base
base = cq.Workplane('XY').box(base_length, base_width, base_height)

# Arms
x_offset = 0.5 * (base_length - wall_thickness)
arm1 = cq.Workplane('XY').transformed(offset=(x_offset, 0, base_height + arm_height/2)).box(wall_thickness, base_width, arm_height)
arm2 = cq.Workplane('XY').transformed(offset=(-x_offset, 0, base_height + arm_height/2)).box(wall_thickness, base_width, arm_height)

# Top bar
bar_z = base_height + arm_height + top_bar_thickness / 2
top_bar = cq.Workplane('XY').transformed(offset=(0, 0, bar_z)).box(base_length, top_bar_width, top_bar_thickness)

result = base.union(arm1).union(arm2).union(top_bar)
result.val().exportStl('CoV.stl')