import cadquery as cq

outer_diameter = 0.702675
wall_thickness = 0.049281
width = 0.75
inner_diameter = outer_diameter - 2 * wall_thickness
radius = outer_diameter / 2

pipe = (
    cq.Workplane("XY")
    .circle(outer_diameter / 2)
    .circle(inner_diameter / 2)
    .extrude(width)
)

box_size = outer_diameter
box = (
    cq.Workplane("XY")
    .box(box_size, box_size, width, centered=(False, True, False))
    .translate((radius, 0, 0))
)

open_pipe = pipe.cut(box)

def is_cut_edge(e):
    center = e.Center()
    return abs(center.x - radius) < 1e-4 and abs(center.z) < width/2 + 1e-4

edges_to_fillet = [e for e in open_pipe.edges().vals() if is_cut_edge(e)]

open_pipe = open_pipe.edges(lambda e: is_cut_edge(e)).fillet(0.01)

open_pipe.val().exportStl("MCTS_with_CoT.stl")