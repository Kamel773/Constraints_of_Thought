import cadquery as cq
base_length = 1.5
base_width = 0.413793
base_height = 0.031034
cutout_length = (base_length - 1.28276) / 2
cutout_width = base_width - 0.31034
fillet_radius = 0.025
result = cq.Workplane('XY').rect(base_length, base_width).extrude(base_height)
def make_cutout():
    p = cq.Workplane('XY')
    pts = [
        (0, 0),
        (cutout_length, 0),
        (cutout_length, cutout_width),
        (0, cutout_width)
    ]
    p = p.polyline(pts).close()
    s = p.extrude(base_height * 2)
    # Fillet the two corners on the long edge (let's pick the (0,0) and (cutout_length,0) corners)
    # Select top face perimeter edges, then pick edges at (0,0)-(cutout_length,0) and (cutout_length,0)-(cutout_length,cutout_width)
    s = s.edges("<Y or >Y").fillet(fillet_radius)
    return s
cutout_y = -cutout_width / 2
cutout1 = make_cutout().translate((-(base_length/2 - cutout_length/2), cutout_y, base_height/2))
cutout2 = make_cutout().translate(((base_length/2 - cutout_length/2), cutout_y, base_height/2))
result = result.cut(cutout1).cut(cutout2)
result.val().exportStl("MCTS_with_Const.stl")
