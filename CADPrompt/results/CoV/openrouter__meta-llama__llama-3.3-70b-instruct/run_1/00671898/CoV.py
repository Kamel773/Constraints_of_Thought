import cadquery as cq
result = cq.Workplane('XY').polyline([(0, 0), (0.225932, 0.102138), (0.338507, 0.059507), (0.338507, 0.135891), (0.676776, 0.05773), (0.676776, 0.089704), (0, 0)]).close().extrude(0.75).translate((-0.349931, 0, 0))
result.val().exportStl('CoV.stl')