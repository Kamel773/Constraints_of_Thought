import cadquery as cq
base_length = 1.5
base_width = 0.413793
base_height = 0.031034
cutout_length = (base_length - 1.28276) / 2
cutout_width = base_width - 0.31034
fillet_radius = 0.025
result = cq.Workplane('XY').rect(base_length, base_width).extrude(base_height)
cutout_x_from_center = (base_length / 2) - (cutout_length / 2)
cutout_y_from_center = 0
def make_cutout_profile():
    p = [
        (0, 0),
        (cutout_length, 0),
        (cutout_length, cutout_width),
        (0, cutout_width)
    ]
    wp = cq.Workplane("XY").polyline(p).close().extrude(base_height)
    # Select all top faces, then all edges parallel to Y for filleting
    wp = wp.faces("<Z").edges("|Y").fillet(fillet_radius)
    return wp
for sign in [-1, 1]:
    x = sign * cutout_x_from_center
    y = cutout_y_from_center
    cutout = (
        make_cutout_profile()
        .translate((x, y, 0))
    )
    result = result.cut(cutout)
result.val().exportStl("MCTS_with_Const.stl")