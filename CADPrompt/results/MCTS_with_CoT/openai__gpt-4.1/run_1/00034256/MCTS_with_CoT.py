import cadquery as cq

base_length = 0.75
u_width = 0.3
wall_thickness = 0.075
base_height = 0.15
leg_height = 0.45
closure_extra = 0.45
closure_width = u_width + closure_extra
closure_thickness = wall_thickness

outer = cq.Workplane("XY").rect(base_length, u_width + 2*wall_thickness).extrude(base_height)
inner = cq.Workplane("XY").rect(base_length - 2*wall_thickness, u_width).extrude(base_height)
profile = outer.cut(inner)

leg_length = leg_height - base_height
leg = cq.Workplane("XY").rect(wall_thickness, leg_length).extrude(u_width + 2*wall_thickness)
leg1 = leg.translate((-(base_length - wall_thickness)/2, 0, base_height + leg_length/2))
leg2 = leg.translate(((base_length - wall_thickness)/2, 0, base_height + leg_length/2))

bracket = profile.union(leg1).union(leg2)

closure = cq.Workplane("XY").rect(closure_thickness, closure_width).extrude(leg_height)
closure_offset_x = base_length/2 + closure_thickness/2
closure = closure.translate((closure_offset_x, 0, leg_height/2))

final = bracket.union(closure)

final.val().exportStl("MCTS_with_CoT.stl")