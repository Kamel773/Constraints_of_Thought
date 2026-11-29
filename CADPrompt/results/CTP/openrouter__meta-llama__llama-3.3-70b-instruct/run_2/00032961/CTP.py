import cadquery as cq
result = cq.Workplane('XY').rect(1.49973, 0.16071).extrude(0.05357)
result = result.faces('>Z').fillet(0.080357/2)
try:
    result = result.faces('<Z').fillet(0.080357/2)
except Exception as e:
    print(f'An error occurred: {e}')
result = result.faces('>Z').hole(0.0401785)
result = result.faces('<Z').hole(0.0401785)
result.val().exportStl('CTP.stl')