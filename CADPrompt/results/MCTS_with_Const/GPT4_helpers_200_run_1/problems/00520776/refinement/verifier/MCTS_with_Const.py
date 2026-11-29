import cadquery as cq
outer_diameter = 1.5
cylinder_height = 0.381001
hole_diameter = 0.060198
result = (
    cq.Workplane("XY")
    .circle(outer_diameter / 2).extrude(cylinder_height)
    .circle(hole_diameter / 2).extrude(cylinder_height)
)
result = result.cut(result)
result = (
    cq.Workplane("XY")
    .circle(outer_diameter / 2).extrude(cylinder_height)
    .faces("<Z").workplane()
    .circle(hole_diameter / 2).cutThruAll()
)
result.val().exportStl("MCTS_with_Const.stl")