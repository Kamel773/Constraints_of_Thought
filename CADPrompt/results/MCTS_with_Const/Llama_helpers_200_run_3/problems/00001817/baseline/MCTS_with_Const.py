import cadquery as cq

table_top = cq.Workplane("XY").rect(1.20302, 0.55872).extrude(0.020134)
leg = cq.Workplane("XY").rect(0.060403, 0.060403).extrude(0.75)
legs = (
    leg.translate((0.5 * (1.20302 - 0.060403), 0.5 * (0.55872 - 0.060403), -0.75))
    + leg.translate((0.5 * (1.20302 - 0.060403), -0.5 * (0.55872 - 0.060403), -0.75))
    + leg.translate((-0.5 * (1.20302 - 0.060403), 0.5 * (0.55872 - 0.060403), -0.75))
    + leg.translate((-0.5 * (1.20302 - 0.060403), -0.5 * (0.55872 - 0.060403), -0.75))
)
result = table_top.union(legs)
result.val().exportStl("MCTS_with_Const.stl")