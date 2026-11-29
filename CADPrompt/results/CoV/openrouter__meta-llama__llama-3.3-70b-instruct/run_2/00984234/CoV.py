import cadquery as cq

# Create the initial rectangle
result = cq.Workplane('XY').rect(0.982759, 0.124138).extrude(0.827586)

# Create the cutouts
cutout1 = cq.Workplane('XY').rect(0.444828, 0.124138).extrude(0.827586)
cutout2 = cq.Workplane('XY').rect(0.444828, 0.124138).extrude(0.827586).translate((0.537931, 0))

# Apply the cutouts
result = result.cut(cutout1).cut(cutout2)

# Translate the result
result = result.translate((-(0.982759/2- 0.444828/2), 0, 0))

# Export the result as an STL file
result.val().exportStl('CoV.stl')