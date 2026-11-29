import cadquery as cq

base_len = 0.75
base_wid = 0.199115
base_height = 0.165929
leg_width = 0.126106
leg_height = 0.225664
u_thickness = (base_wid - leg_width) / 2
u_inner_len = base_len - 2 * leg_height
u_inner_wid = base_wid - 2 * u_thickness

overlap = 0.01

wp = cq.Workplane('XY')
# First, create base and inner rectangle (faces), then extrude, then cut
base_face = wp.rect(base_len, base_wid)
solid = base_face.extrude(base_height)
inner_face = cq.Workplane('XY').rect(u_inner_len, u_inner_wid).extrude(base_height)
u_base = solid.cut(inner_face)

left_leg_x = -base_len / 2 + leg_height / 2 - overlap / 2
left_leg_y = -base_wid / 2 + leg_width / 2 - overlap / 2
right_leg_x = base_len / 2 - leg_height / 2 + overlap / 2
right_leg_y = -base_wid / 2 + leg_width / 2 - overlap / 2

left_leg = cq.Workplane('XY').center(left_leg_x, left_leg_y).rect(leg_height + overlap, leg_width + overlap).extrude(base_height)
right_leg = cq.Workplane('XY').center(right_leg_x, right_leg_y).rect(leg_height + overlap, leg_width + overlap).extrude(base_height)

result = u_base.union(left_leg).union(right_leg)

result.val().exportStl('CoV.stl')