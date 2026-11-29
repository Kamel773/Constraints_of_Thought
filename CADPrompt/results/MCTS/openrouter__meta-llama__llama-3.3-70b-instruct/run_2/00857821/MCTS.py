from cadquery import cq

diameter = 0.374906
height = 0.1875
radius = diameter / 2

diamond_shape = (cq.Workplane('XY')
                .moveTo(diameter/2, diameter*2 - 0.187124)
                .circle(radius)
                .polygon(4, diameter)
                .consolidate()
                .extrude(height)
                .translate((0, 0, -height/2))
                 )
result = diamond_shape.val().exportStl('MCTS.stl')