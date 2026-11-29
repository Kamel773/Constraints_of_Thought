import cadquery as cq

main_length = 0.636792
main_width = 0.56638
main_height = 0.099057
side_tab_length = main_length + 0.113207 * 2
side_tab_width = 0.141509
hole_diameter = 0.318396

wp = cq.Workplane('XY')
left_tab_center_y = main_width / 2 + side_tab_width / 2
right_tab_center_y = -main_width / 2 - side_tab_width / 2
profile = (
    wp.rect(main_length, main_width)
    .extrude(0.01)
    .union(
        cq.Workplane('XY').center(0, left_tab_center_y).rect(side_tab_length, side_tab_width).extrude(0.01)
    )
    .union(
        cq.Workplane('XY').center(0, right_tab_center_y).rect(side_tab_length, side_tab_width).extrude(0.01)
    )
)
profile = profile.faces('>Z').wires().toPending()
solid = profile.extrude(main_height)
# Only select one set of co-planar faces for workplane/hole
result = solid.faces('>Z').workplane(centerOption="CenterOfMass").hole(hole_diameter)
result.val().exportStl("MCTS_with_Const.stl")