import cadquery as cq
length = 1.08869
width = 0.870954
height = 0.108869
fillet_radius = 0.217746
cutout_diameter = 0.195965
cutout_offset_left = 0.228625
half_length = length / 2
half_width = width / 2
wp = cq.Workplane('XY').rect(length, width)
solid = wp.extrude(height)
def is_top_edge(e):
    verts = e.Vertices()
    zs = [v.Z for v in verts]
    return all(abs(z - height) < 1e-8 for z in zs)
solid = solid.edges(is_top_edge).fillet(fillet_radius)
cutout_center_x = -half_length + cutout_offset_left
solid = solid.faces('+Z').workplane(centerOption='CenterOfMass').center(cutout_center_x, 0).hole(cutout_diameter)
result = solid
result.val().exportStl('MCTS_with_Const.stl')