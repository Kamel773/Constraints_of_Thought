import cadquery as cq
result = cq.Workplane('XY').rect(0.058594, 0.75).extrude(0.216797)
try:
    result = result.fillet(0.058594/2)
except Exception as e:
    print(f'Error: {str(e)}')
result.val().exportStl('CTP.stl')