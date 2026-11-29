import cadquery as cq

main_length = 1.5
main_width = 0.413793
main_height = 0.031034
cutout_length = (main_length - 1.28276) / 2
cutout_width = main_width - 0.31034
fillet_radius = 0.025

result = cq.Workplane("XY").rect(main_length, main_width).extrude(main_height)

x_offset = (main_length / 2) - (cutout_length / 2)

def is_edge_at_long_end(edge, x_c, sign):
    verts = edge.Vertices()
    for v in verts:
        if abs(v.X - (x_c + sign * (cutout_length/2))) < 1e-5:
            return True
    return False

for sign in [+1, -1]:
    x_c = sign * x_offset
    cut_sketch = (
        cq.Workplane("XY")
        .center(x_c, 0)
        .rect(cutout_length, cutout_width)
    )
    cut_shape = cut_sketch.extrude(main_height + 0.002)
    all_edges = cut_shape.edges("|Z").vals()
    edges = [e for e in all_edges if is_edge_at_long_end(e, x_c, sign)]
    if edges:
        # Apply fillet to selection using .edges(...).fillet()
        cut_shape = cut_shape.edges(lambda e: e in edges).fillet(fillet_radius)
    result = result.cut(cut_shape.translate((0,0,0)))

result.val().exportStl("MCTS_with_Const.stl")