import cadquery as cq

# Parameters
default_centered = True  # Since 'center' isn't a parameter, rects are always centered in CadQuery
base_length = 0.75
u_width = 0.3
wall_thickness = (base_length - u_width) / 2
close_rect_extra_width = 0.45
base_height = 0.15
total_height = 0.45
depth = wall_thickness

wp = cq.Workplane('XY')

# Create outer U profile as a wire, then extrude to solid
u_outer = wp.rect(base_length, total_height).extrude(depth)

# Create inner cutout as a solid, position it correctly
u_inner = (
    cq.Workplane('XY')
    .rect(u_width, total_height - base_height)
    .translate((0, base_height/2 + (total_height - base_height)/2))
    .extrude(depth)
)

main = u_outer.cut(u_inner)

# Fill rectangle
fill_rec = (
    cq.Workplane('XY')
    .rect(u_width, total_height - base_height)
    .translate((0, base_height/2 + (total_height - base_height)/2))
    .extrude(depth)
)

# Close rectangle
close_rec = (
    cq.Workplane('XY')
    .rect(u_width + close_rect_extra_width, wall_thickness)
    .translate((0, total_height - wall_thickness/2))
    .extrude(depth)
)

result = main.union(fill_rec).union(close_rec)
result.val().exportStl('CTP.stl')