import cadquery as cq
base_length = 1.5
base_width = 0.413793
base_height = 0.031034
cutout_length = (base_length - 1.28276) / 2
cutout_width = base_width - 0.31034
fillet_radius = 0.025
result = cq.Workplane('XY').rect(base_length, base_width).extrude(base_height)
cutout_x_offset = (base_length / 2) - (cutout_length / 2)
cutout_y_offset = 0
def make_cutout():
    wp = cq.Workplane('XY')
    wp = wp.moveTo(0, 0)
    wp = wp.lineTo(cutout_length, 0)
    wp = wp.lineTo(cutout_length, cutout_width)
    wp = wp.lineTo(0, cutout_width)
    wp = wp.close()
    wp = wp.extrude(base_height * 2)
    wp = wp.edges('|Z').fillet(fillet_radius)
    return wp
cutout1 = make_cutout().translate((-(cutout_x_offset), -cutout_width / 2, base_height / 2))
cutout2 = make_cutout().translate(((cutout_x_offset), -cutout_width / 2, base_height / 2))
for cutout in [cutout1, cutout2]:
    result = result.cut(cutout)
result.val().exportStl("MCTS_with_Const.stl")