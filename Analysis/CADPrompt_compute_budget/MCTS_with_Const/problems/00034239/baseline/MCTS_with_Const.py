import cadquery as cq
length = 1.5
width = 1.2
height = 0.15
large_hole_dia = 0.675
small_hole_dia = 0.1968
edge_offset = 0.033
# Create base prism
result = cq.Workplane("XY").box(length, width, height)
# Cut large central hole
result = result.faces("+Z").workplane(centerOption="CenterOfBoundBox").hole(large_hole_dia)
# Cut left small hole
left_x = -length/2 + edge_offset
result = result.faces("+Z").workplane(centerOption="CenterOfBoundBox").center(left_x, 0).hole(small_hole_dia)
# Cut right small hole
right_x = length/2 - edge_offset
result = result.faces("+Z").workplane(centerOption="CenterOfBoundBox").center(right_x, 0).hole(small_hole_dia)
result.val().exportStl("MCTS_with_Const.stl")