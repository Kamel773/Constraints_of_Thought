from cadquery import cq

cq.Workplane('XY').rect(0.982759, 0.124138).extrude(0.827586).cut(
    (cq.Workplane('XY').rect(0.444828, 0.124138).translate((0, -0.124138))).extrude(0.827586)
).cut(
    (cq.Workplane('XY').rect(0.444828, 0.124138).translate((0.982759 - 0.444828, -0.124138))).extrude(0.827586)
).translate((0, 0, 0.077586)).translate((-0.982759/2 + 0.444828/2, 0, 0)).val().exportStl("CoT.stl")