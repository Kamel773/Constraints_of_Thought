import cadquery as cq

diameter = 0.374906
height = 0.1875

circle = (cq.Workplane('XY').moveTo(diameter/2, diameter*2 - 0.187124).circle(diameter/2).extrude(height))
polygon = (cq.Workplane('XY').polyline([(0,0), (0,diameter), ((diameter*0.7) + 0.01883 - 0.0001, diameter)]).close().extrude(height))
combined_shape = circle.union(polygon)
result = combined_shape.translate((0,0,height/2))
result.val().exportStl("MCTS_with_Const.stl")