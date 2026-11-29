from cadquery import cq

cq.Workplane("XY").polygon(6, 1.15342).extrude(0.249723).union(
    cq.Workplane("XY").polygon(6, 0.865066).translate((0, 0, 0.249723)).extrude(0.199778).rotate((0, 0, 0), (0, 0, 1), 10)
).union(
    cq.Workplane("XY").polygon(6, 0.576711).translate((0, 0, 0.249723 + 0.199778)).extrude(0.099889).rotate((0, 0, 0), (0, 0, 1), 20)
).union(
    cq.Workplane("XY").polygon(3, 0.228054 * 2 / (3 ** 0.5)).translate((0, 0, 0.249723 + 0.199778 + 0.099889)).extrude(0.079911).rotate((0, 0, 0), (0, 0, 1), 30)
).val().exportStl("CoT_RS.stl")