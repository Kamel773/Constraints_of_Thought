import cadquery as cq

cq.Workplane = cq.Workplane
result = (cq.Workplane('XY').rect(1.05974, 0.362338).extrude(0.362338).faces('<Z').rect(0.954546, 0.261039).cutThruAll().faces('<Z').fillet(0.01).union(cq.Workplane('XY').rect(0.041039, 0.136796).extrude(0.314632).translate((0.5*(1.05974-0.041039), 0.5*(0.362338-0.136796), -0.362338)))).union(cq.Workplane('XY').rect(0.041039, 0.136796).extrude(0.314632).translate((0.5*(1.05974-0.041039), -0.5*(0.362338-0.136796), -0.362338))).union(cq.Workplane('XY').circle(0.054261).extrude(0.314632).translate((0, -0.5*(0.362338-0.136796+0.108522), -0.362338+0.157316)))
result.val().exportStl('CTP.stl')