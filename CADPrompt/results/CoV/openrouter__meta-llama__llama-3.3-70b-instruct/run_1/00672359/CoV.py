import cadquery as cq

dd = cq.Workplane('XY').rect(0.32592, 0.32592)
result = dd.faces('>Z').wires().add(cq.Workplane('XY').polyline([(0, 0), (0.32592,0), (0, 0.32592)]).close())
result = result.extrude(0.023387)
result.val().exportStl('CoV.stl')