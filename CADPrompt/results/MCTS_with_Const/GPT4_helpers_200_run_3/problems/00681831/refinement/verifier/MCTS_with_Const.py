import cadquery as cq

cyl_diam = 0.955953
cyl_width = 0.295686
trap_base = 0.163062
trap_height = cyl_diam - 0.698688

cylinder = cq.Workplane("XY").circle(cyl_diam/2).extrude(cyl_width)

trap_y = cyl_diam/2
trap_x0 = -trap_base/2
trap_x1 = trap_base/2
trap_pts = [
    (trap_x0, trap_y),
    (trap_x1, trap_y),
    (trap_x1, trap_y - trap_height),
    (trap_x0, trap_y - trap_height)
]
trapezium = (
    cq.Workplane("XY")
    .workplane(offset=cyl_width)
    .polyline(trap_pts)
    .close()
    .extrude(-cyl_width - 1.0)
)
model = cylinder.cut(trapezium)
result = model.translate((0, cyl_width/2, -0.272116))
result.val().exportStl("MCTS_with_Const.stl")
