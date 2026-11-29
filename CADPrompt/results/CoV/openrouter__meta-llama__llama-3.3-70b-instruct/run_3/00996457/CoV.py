import cadquery as cq

cq.Workplane('XY').moveTo(0.260308/2, 0).circle(0.489821).extrude(0.006808).val().exportStl('CoV.stl')
# If you want to cut a circle from the solid, you should first create the solid, then cut it
result = (cq.Workplane('XY')
           .moveTo(0.260308/2, 0).circle(0.489821).extrude(0.006808))
result = result.cut((cq.Workplane('XY')
                          .moveTo(0.260308/2, 0).circle(0.319623).extrude(0.006808)))
result.val().exportStl('CoV.stl')