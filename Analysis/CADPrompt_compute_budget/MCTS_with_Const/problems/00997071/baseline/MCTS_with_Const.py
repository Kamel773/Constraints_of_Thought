import cadquery as cq

main_length = 0.636792
main_width = 0.56638
side_length = main_length + 0.113207*2
side_width = 0.141509
extrude_height = 0.099057
hole_diameter = 0.318396

wp = cq.Workplane('XY')
# Create main rectangle as a solid
profile = wp.rect(main_length, main_width).extrude(extrude_height)

side_rect_y_offset = (main_width/2) + (side_width/2)

# Add top side rectangle as a solid
side_top = cq.Workplane('XY').center(0, side_rect_y_offset).rect(side_length, side_width).extrude(extrude_height)
# Add bottom side rectangle as a solid
side_bottom = cq.Workplane('XY').center(0, -side_rect_y_offset).rect(side_length, side_width).extrude(extrude_height)

# Union all solids
solid = profile.union(side_top).union(side_bottom)

# Cut circular hole through center
result = solid.faces('>Z').workplane(centerOption='CenterOfBoundBox').hole(hole_diameter)

result.val().exportStl("MCTS_with_Const.stl")