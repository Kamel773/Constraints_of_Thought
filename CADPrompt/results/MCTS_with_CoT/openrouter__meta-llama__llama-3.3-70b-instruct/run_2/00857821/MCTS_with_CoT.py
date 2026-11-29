import cadquery as cq

diameter = 0.374906
height = 0.1875
radius = diameter / 2

cq.Workplane('XY').moveTo(diameter/2, diameter*2 - 0.187124).circle(radius).moveTo(0,0).lineTo(0,diameter).lineTo((diameter*.7) + 0.01883 - 0.0001, diameter).close().extrude(height).translate((0,0,-height/2)).val().exportStl("MCTS_with_CoT.stl")