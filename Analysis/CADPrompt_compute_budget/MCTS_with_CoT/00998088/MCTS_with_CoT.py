import cadquery as cq

main_length = 1.5
main_width = 0.413793
main_height = 0.031034

cutout_length = (main_length - 1.28276) / 2
cutout_width = main_width - 0.31034
fillet_radius = 0.025

main_plate = (
    cq.Workplane('XY')
    .center(-main_length/2, -main_width/2)
    .rect(main_length, main_width)
    .extrude(main_height)
)

def two_corner_fillet_rect_fixed(length, width, fillet_radius, fillet_indices):
    wp = cq.Workplane('XY').rect(length, width).extrude(main_height * 2)
    all_verts = wp.vertices().vals()
    verts_to_fillet = [all_verts[i] for i in fillet_indices]
    vert_coords = [(v.Center().x, v.Center().y, v.Center().z) for v in verts_to_fillet]
    def edge_at_selected_vertex_selector():
        edges_to_keep = []
        for e in wp.edges().vals():
            verts = list(e.Vertices())
            for v in verts:
                p = v.Point()
                vx = p.X()
                vy = p.Y()
                vz = p.Z()
                for cx, cy, cz in vert_coords:
                    if abs(vx - cx) < 1e-6 and abs(vy - cy) < 1e-6 and abs(vz - cz) < 1e-6:
                        edges_to_keep.append(e)
                        break
                else:
                    continue
                break
        return edges_to_keep
    edges_to_fillet = edge_at_selected_vertex_selector()
    wp = wp.edges(lambda e: e in edges_to_fillet).fillet(fillet_radius)
    return wp

left_cutout_solid = two_corner_fillet_rect_fixed(cutout_length, cutout_width, fillet_radius, [0,1])
left_cutout_solid = left_cutout_solid.translate(( -main_length/2 + cutout_length/2, -main_width/2 + cutout_width/2, 0))

right_cutout_solid = two_corner_fillet_rect_fixed(cutout_length, cutout_width, fillet_radius, [0,1])
right_cutout_solid = right_cutout_solid.translate((main_length/2 - cutout_length/2, -main_width/2 + cutout_width/2, 0))

result = (
    main_plate
    .cut(left_cutout_solid)
    .cut(right_cutout_solid)
)

result.val().exportStl("MCTS_with_CoT.stl")