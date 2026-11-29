import cadquery as cq
# U-shape base dimensions
base_length = 0.75
base_width = 0.3
base_height = 0.15
# Wall thickness for U-shape (assume reasonable value so the U walls exist)
wall_thickness = 0.1
# Rectangle cap dimensions
cap_extra_width = 0.45
cap_width = base_width + cap_extra_width
cap_length = wall_thickness # Cap closes open end, so thickness matches U wall
cap_height = 0.3 # Cap height above base (to reach total 0.45 units in total)
total_height = base_height + cap_height
# Draw U-shaped base profile
w = cq.Workplane("XY")
# Outer U rectangle
w = w.moveTo(-base_length/2, -base_width/2)
w = w.line(base_length, 0)
w = w.line(0, base_width)
w = w.line(-base_length, 0)
w = w.close()
# Inner cutout (subtracted to form U)
w = w.extrude(base_height)
w = w.faces("<Z").workplane()
# Inner rectangle dimensions
inner_length = base_length - 2*wall_thickness
inner_width = base_width - wall_thickness
w = w.rect(inner_length, inner_width, centered=True)
w = w.cutBlind(-base_height)
# Add rectangle cap to close U
# Cap sits on top of base, at the open end of the U (assume open end is +Y)
cap_center_y = base_width/2 + (cap_length/2)
w = w.faces(">Z").workplane()
w = w.center(0, cap_center_y)
w = w.rect(base_length, cap_width, centered=True)
w = w.extrude(cap_height)
result = w
result.val().exportStl("MCTS_with_Const.stl")