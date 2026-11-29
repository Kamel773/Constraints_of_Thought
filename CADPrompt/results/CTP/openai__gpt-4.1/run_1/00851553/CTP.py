import cadquery as cq

top_length = 1.05974
top_width = 0.362338
top_depth = top_width
inner_length = 0.954546
inner_width = 0.261039
inner_depth = 0.314632
leg_length = 0.041039
leg_width = 0.136796
leg_height = 0.314632
rod_diameter = 0.108522
rod_radius = rod_diameter / 2
rod_length = top_length - 2 * leg_length
rod_offset_from_bottom = rod_radius + 0.01

# The 'center' keyword argument is not supported by box(). Instead, boxes are always centered by default in CadQuery 2.x, or you can control location via .translate() or .center().
# Remove 'center=True' from all .box() calls.

main = cq.Workplane('XY').box(top_length, top_width, top_depth)
hollow = (
    cq.Workplane('XY')
    .box(inner_length, inner_width, inner_depth)
    .translate((0, 0, (inner_depth - top_depth) / 2))
)
main = main.cut(hollow)
leg_left = (
    cq.Workplane('XY')
    .box(leg_length, leg_width, leg_height)
    .translate((-(top_length / 2 - leg_length / 2), 0, -(top_depth / 2 + leg_height / 2)))
)
leg_right = (
    cq.Workplane('XY')
    .box(leg_length, leg_width, leg_height)
    .translate(((top_length / 2 - leg_length / 2), 0, -(top_depth / 2 + leg_height / 2)))
)
main = main.union(leg_left).union(leg_right)
rod = (
    cq.Workplane('XZ')
    .center(0, -(top_depth/2+leg_height) + rod_offset_from_bottom)
    .cylinder(rod_length, rod_radius)
    .rotate((0,0,0), (0,1,0), 90)
)
main = main.union(rod)
result = main
result.val().exportStl('CTP.stl')