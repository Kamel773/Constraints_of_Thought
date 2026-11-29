import cadquery as cq

top_length = 1.05974
top_width = 0.362338
top_thickness = 0.362338
inner_length = 0.954546
inner_width = 0.261039
inner_depth = 0.314632
leg_length = 0.041039
leg_width = 0.136796
leg_height = 0.314632
rod_diameter = 0.108522
rod_length = top_length - 2 * leg_length
rod_offset_from_bottom = 0.05 * leg_height

# Create the top
top = cq.Workplane('XY').rect(top_length, top_width).extrude(top_thickness)

# Cut the inner part out
inner_cut = cq.Workplane('XY').rect(inner_length, inner_width).extrude(inner_depth)
top = top.cut(inner_cut)

# Create the left leg
left_leg = (
    cq.Workplane('XY')
    .center(-(top_length / 2 - leg_length / 2), 0)
    .rect(leg_length, leg_width)
    .extrude(-leg_height)
)

# Create the right leg
right_leg = (
    cq.Workplane('XY')
    .center((top_length / 2 - leg_length / 2), 0)
    .rect(leg_length, leg_width)
    .extrude(-leg_height)
)

legs = left_leg.union(right_leg)

# Create the rod
rod_center_z = -leg_height + rod_offset_from_bottom
rod = (
    cq.Workplane('YZ')
    .workplane(offset=rod_center_z)
    .center(0, 0)
    .circle(rod_diameter / 2)
    .extrude(rod_length)
)

# Combine all parts
result = top.union(legs).union(rod)

# Export to STL
result.val().exportStl("CTP.stl")