import cadquery as cq
base_diameter = 0.567213
base_height = 0.5625
top_diameter = 0.266022
top_height = 0.1875
result = (
    cq.Workplane("XY")
    .circle(base_diameter / 2)
    .extrude(base_height)
    .faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .circle(top_diameter / 2)
    .extrude(top_height)
)
result.val().exportStl("MCTS_with_Const.stl")