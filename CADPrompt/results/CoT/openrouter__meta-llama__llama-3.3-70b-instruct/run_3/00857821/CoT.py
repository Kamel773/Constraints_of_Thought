from cadquery import cq

diameter = 0.374906
height = 0.1875
radius = diameter /2

cq_obj = (cq.Workplane('XY')
            .circle(radius)
            .polygon(3, diameter)
            .combine()
            .extrude(height)
            .translate((0,0,-height/2))
            )

cq_obj.val().exportStl('CoT.stl')