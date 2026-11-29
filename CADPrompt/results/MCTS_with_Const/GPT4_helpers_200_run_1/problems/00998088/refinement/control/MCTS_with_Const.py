import cadquery as cq

main_length = 1.5
main_width = 0.413793
main_height = 0.031034
cutout_length = (main_length - 1.28276) / 2
cutout_width = main_width - 0.31034
fillet_radius = 0.025

result = cq.Workplane('XY').rect(main_length, main_width).extrude(main_height)

x_offset = (main_length / 2) - (cutout_length / 2)
y_offset = 0

for sign in [+1, -1]:
    x_c = sign * x_offset
    cut_sketch = (
        cq.Workplane("XY")
        .center(x_c, y_offset)
        .rect(cutout_length, cutout_width)
    )
    verts = [
        (x_c + (cutout_length/2), cutout_width/2),
        (x_c + (cutout_length/2), -cutout_width/2),
        (x_c - (cutout_length/2), cutout_width/2),
        (x_c - (cutout_length/2), -cutout_width/2)
    ]
    if sign == 1:
        fillet_indices = [0, 1]
        x_target = max(pt[0] for pt in verts)
    else:
        fillet_indices = [2, 3]
        x_target = min(pt[0] for pt in verts)
    # The selector should use single '=' for equality in CadQuery string selectors
    cut_profile = (
        cut_sketch.vertices("<X={}>".format(round(x_target, 6)))
        .fillet(fillet_radius)
        .extrude(-main_height - 0.001)
    )
    result = result.cut(cut_profile)

result.val().exportStl("MCTS_with_Const.stl")
