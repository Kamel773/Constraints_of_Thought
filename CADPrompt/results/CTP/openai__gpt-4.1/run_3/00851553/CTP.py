import cadquery as cq

top_length = 1.05974
top_width = 0.362338
top_height = 0.362338
inner_length = 0.954546
inner_width = 0.261039
inner_depth = 0.314632
leg_length = 0.041039
leg_width = 0.136796
leg_height = 0.314632
rod_diameter = 0.108522
rod_length = top_length - 2 * leg_length
rod_offset = 0.05 * leg_height

# The 'center' argument in box() is not valid in modern CadQuery v2+; boxes are always centered on the workplane origin.
outer_box = cq.Workplane('XY').box(top_length, top_width, top_height)
inner_box = cq.Workplane('XY').box(inner_length, inner_width, inner_depth)
base = outer_box.cut(inner_box)

# For legs, position using center() and transformed().
leg_left = (
    cq.Workplane('XY')
    .center(-top_length / 2 + leg_length / 2, 0)
    .transformed(offset=(0, 0, -top_height / 2 - leg_height / 2))
    .box(leg_length, leg_width, leg_height)
)
leg_right = (
    cq.Workplane('XY')
    .center(top_length / 2 - leg_length / 2, 0)
    .transformed(offset=(0, 0, -top_height / 2 - leg_height / 2))
    .box(leg_length, leg_width, leg_height)
)

# Cylinder: remove center and axis arguments, handled by workplane orientation and transformed().
rod = (
    cq.Workplane('YZ')
    .transformed(offset=(0, 0, -top_height / 2 - leg_height + rod_offset))
    .cylinder(rod_length, rod_diameter / 2)
)

result = base.union(leg_left).union(leg_right).union(rod)
result.val().exportStl('CTP.stl')