import cadquery as cq

base_width = 0.440093
base_height = 0.143395
base_depth = 0.143395
wall_height = 0.131228
wall_outer_width = base_width
wall_outer_height = base_height
inner_width = 0.382387
inner_height = 0.121321
fillet_radius = 0.017381
translate_x = base_width/2 - 0.030417
translate_y = base_height/2 - 0.030417 + 0.001564
translate_z = (base_depth + wall_height)/2

result = (
    cq.Workplane('XY')
    .rect(base_width, base_height)
    .extrude(base_depth)
)

walls = (
    result.faces('+Z')
    .workplane()
    .rect(wall_outer_width, wall_outer_height)
    .rect(inner_width, inner_height)
    .extrude(wall_height, combine=False)
)

points = [(-inner_width/2, -inner_height/2), (inner_width/2, -inner_height/2), (inner_width/2, inner_height/2), (-inner_width/2, inner_height/2)]
vertical_edges = list(walls.edges('|Z'))
inner_edges = []
for px, py in points:
    edge = min(vertical_edges, key=lambda e: (e.Center().x - px)**2 + (e.Center().y - py)**2)
    inner_edges.append(edge)
inner_edges = list({id(e): e for e in inner_edges}.values())
walls = walls.edges(cq.selectors.NearestToPointSelector([(e.Center().x, e.Center().y, e.Center().z) for e in inner_edges], tol=1e-5)).fillet(fillet_radius)

result = walls.translate((translate_x, translate_y, translate_z))

result.val().exportStl("MCTS_with_Const.stl")
