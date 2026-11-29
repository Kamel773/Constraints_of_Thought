import cadquery as cq

length = 1.05974
width = 0.362338
depth = 0.362338
inner_length = 0.954546
inner_width = 0.261039
inner_depth = 0.314632
leg_length = 0.041039
leg_width = 0.136796
leg_height = 0.314632
rod_diameter = 0.108522

result = cq.Workplane('XY').box(length, width, depth)

result = result.faces('>Z').workplane(centerOption='CenterOfBoundBox').center(0, 0).rect(inner_length, inner_width).cutBlind(-inner_depth)

leg_y = (width - leg_width) / 2
leg_x_offset = (length - leg_length) / 2
leg_z = -depth / 2 - leg_height / 2

left_leg = (cq.Workplane('XY')
    .center(-leg_x_offset, 0)
    .box(leg_length, leg_width, leg_height)
    .translate((0, 0, leg_z)))

right_leg = (cq.Workplane('XY')
    .center(leg_x_offset, 0)
    .box(leg_length, leg_width, leg_height)
    .translate((0, 0, leg_z)))

result = result.union(left_leg).union(right_leg)

rod_length = length - leg_length
rod_z = -depth / 2 - leg_height + rod_diameter / 2 + 0.01
rod = (cq.Workplane('XY')
    .center(0, 0)
    .workplane(offset=rod_z)
    .cylinder(height=rod_length, radius=rod_diameter/2, direct=(1, 0, 0)))

result = result.union(rod)

result.val().exportStl("MCTS_with_CoT.stl")