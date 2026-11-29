import cadquery as cq

main_length = 1.5
main_width = 0.413793
main_height = 0.031034

cutout_length = (main_length - 1.28276)/2
cutout_width = main_width - 0.31034
fillet_radius = 0.025

cutout_y = 0
cutout_x_offset = (main_length/2) - (cutout_length/2)

result = cq.Workplane("XY").rect(main_length, main_width).extrude(main_height)

def cutout_sketch():
    # Make a 2D rectangle and fillet the vertices on X == -cutout_length/2 (left side)
    r = cq.Workplane("XY").rect(cutout_length, cutout_width)
    # Fillet left-side vertices BEFORE extrusion
    r = r.vertices("<X").fillet(fillet_radius)
    shape = r.extrude(main_height + 0.01)
    return shape

left_cutout = cutout_sketch().translate((-cutout_x_offset, cutout_y, 0))
right_cutout = cutout_sketch().translate((cutout_x_offset, cutout_y, 0))

result = result.cut(left_cutout)
result = result.cut(right_cutout)

result.val().exportStl("MCTS_with_CoT.stl")