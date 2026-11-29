from cadquery import cq

diameter = 0.374906
height = 0.1875

cq = cq.Workplane("XY").moveTo(diameter/2, diameter*2 - 0.187124).circle(diameter/2).moveTo(0,0).polyline([(0,diameter), ((diameter*.7) + 0.01883 - 0.0001, diameter)]).close().extrude(height).translate((0,0,-height/2))
result = cq.val().exportStl("ToT.stl")