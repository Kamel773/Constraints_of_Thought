import cadquery as cq
outer_diameter = 0.702675
wall_thickness = 0.049281
width = 0.75
inner_diameter = outer_diameter - 2 * wall_thickness
radius = outer_diameter / 2
pipe = (
    cq.Workplane("XY")
    .circle(radius)
    .circle(inner_diameter / 2)
    .extrude(width)
)
box_size = outer_diameter
box_width = width
box = (
    cq.Workplane("XY")
    .box(box_size, box_size, box_width, combine=False)
    .translate((box_size / 2, 0, box_width / 2))
)
pipe_cut = pipe.cut(box)
def is_longitudinal(e):
    v = e.tangentAt(0.5)
    return abs(v.z) > 0.99
# Select only edges that fulfill the filter
edges_to_fillet = pipe_cut.edges().filter(is_longitudinal)
if edges_to_fillet.size() > 0:
    final = edges_to_fillet.fillet(0.01)
else:
    final = pipe_cut
final.val().exportStl("MCTS_with_CoT.stl")