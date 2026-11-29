import cadquery as cq
base_width = 0.440093
base_height = 0.143395
base_depth = 0.143395
wall_outer_width = 0.440093
wall_outer_height = 0.143395
wall_inner_width = 0.382387
wall_inner_height = 0.721321
wall_height = 0.131228
inner_corner_radius = 0.017381
trans_x = wall_inner_height/2 - 0.030417
trans_y = wall_inner_width/2 - 0.030417 + 0.001564
trans_z = (base_depth + wall_height)/2
result = (
    cq.Workplane("XY")
    .rect(base_width, base_height)
    .extrude(base_depth)
)
result = (
    result
    .faces("+Z")
    .workplane()
    .center(0, 0)
    .rect(wall_outer_width, wall_outer_height)
    .rect(wall_inner_width, wall_inner_height, forConstruction=False)
    .extrude(wall_height, combine=False)
)
outer = (
    cq.Workplane("XY")
    .rect(wall_outer_width, wall_outer_height)
    .extrude(wall_height)
)
inner = (
    cq.Workplane("XY")
    .rect(wall_inner_width, wall_inner_height)
    .extrude(wall_height)
)
walls = outer.cut(inner)
walls = walls.edges("<Z").fillet(inner_corner_radius)
walls = walls.translate((0, 0, base_depth))
final = result.union(walls)
length = wall_inner_height
width = wall_inner_width
height = base_depth + wall_height
final = final.translate((length/2 - 0.030417, width/2 - 0.030417 + 0.001564, height/2))
final.val().exportStl("MCTS_with_CoT.stl")