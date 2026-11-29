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

def cutout_profile():
    p = cq.Workplane('XY').rect(cutout_length, cutout_width, forConstruction=False)
    wire = p.objects[0]
    verts = list(wire.Vertices())
    vs = sorted(verts, key=lambda v: (round(v.X,8), round(v.Y,8)))
    filleted_wire = wire.fillet(fillet_radius, [vs[2], vs[3]])
    return filleted_wire

for x_sign in [-1, 1]:
    cut_profile = cutout_profile()
    result = result.faces('>Z').workplane(centerOption='CenterOfMass').transformed(offset=(x_sign*x_offset, y_offset, 0)).add(cut_profile).cutBlind(-main_height)

result.val().exportStl("MCTS_with_Const.stl")