import cadquery as cq

bench_len = 1.05974
bench_wid = 0.362338
bench_thk = 0.362338

hollow_len = 0.954546
hollow_wid = 0.261039
hollow_dep = 0.314632

leg_len = 0.041039
leg_wid = 0.136796
leg_ht = 0.314632

rod_dia = 0.108522
rod_len = bench_len - 2 * (0.5 * (bench_len - hollow_len) - 0.5 * leg_len)

bench = (
    cq.Workplane("XY")
    .rect(bench_len, bench_wid)
    .extrude(bench_thk)
)

bench = (
    bench.faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .rect(hollow_len, hollow_wid)
    .cutBlind(-hollow_dep)
)

leg_y = 0
leg_x_left = -0.5 * (bench_len - leg_len)
leg_x_right = 0.5 * (bench_len - leg_len)
leg_z = -bench_thk

leg_left = (
    cq.Workplane("XY")
    .transformed(offset=(leg_x_left, leg_y, leg_z - 0.5 * leg_ht))
    .box(leg_len, leg_wid, leg_ht)
)
leg_right = (
    cq.Workplane("XY")
    .transformed(offset=(leg_x_right, leg_y, leg_z - 0.5 * leg_ht))
    .box(leg_len, leg_wid, leg_ht)
)

rod_z = leg_z - leg_ht + 0.5 * rod_dia
rod_x = 0
rod_y = 0
rod_start_x = leg_x_left + 0.5 * leg_len
rod_end_x = leg_x_right - 0.5 * leg_len

rod_cx = 0.5 * (rod_start_x + rod_end_x)
rod_cy = 0
rod_cz = rod_z
rod_actual_len = abs(rod_end_x - rod_start_x)

rod = (
    cq.Workplane("YZ")
    .center(rod_cy, rod_cz)
    .workplane(origin=(rod_cx, 0, 0))
    .circle(0.5 * rod_dia)
    .extrude(rod_actual_len, both=True)
)

result = bench.union(leg_left).union(leg_right).union(rod)

result.val().exportStl("MCTS_with_Const.stl")