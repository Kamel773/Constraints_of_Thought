import cadquery as cq
cyl_diameter = 0.955953
cyl_width = 0.295686
trap_base = 0.163062
trap_top = 0.163062
trap_height = cyl_diameter - 0.698688
translate_vec = (0, cyl_width/2, -0.272116)
wp = cq.Workplane('XY')
circle = wp.circle(cyl_diameter/2).extrude(cyl_width)
trap_y0 = cyl_diameter/2
trap_y1 = trap_y0 - trap_height
trap_x0 = -trap_base/2
trap_x1 = trap_base/2
trapezium = (
    cq.Workplane('XY')
    .polyline([
        (trap_x0, trap_y0),
        (trap_x1, trap_y0),
        (trap_x1, trap_y1),
        (trap_x0, trap_y1),
        (trap_x0, trap_y0)
    ]).close()
    .extrude(cyl_width)
)
profile = circle.cut(trapezium)
result = profile.translate(translate_vec)
result.val().exportStl("MCTS_with_CoT.stl")