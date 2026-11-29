import cadquery as cq

# Create a new workplane
result = cq.Workplane('XY').rect(0.982759, 0.124138).extrude(0.827586)

# Cut out two rectangles from the original rectangle
cutout1 = cq.Workplane('XY').rect(0.444828, 0.124138).translate((-0.491379, -0.062069, 0)).extrude(0.827586)
cutout2 = cq.Workplane('XY').rect(0.444828, 0.124138).translate((0.491379, -0.062069, 0)).extrude(0.827586)

result = result.cut(cutout1).cut(cutout2)

# Translate the result
result = result.translate((0, 0.077586, 0))

# Export the result as an STL file
result.val().exportStl('CTP.stl')