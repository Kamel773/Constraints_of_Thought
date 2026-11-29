import cadquery as cq

# Define the cutout dimensions
cutout_width = 0.413793 - 0.31034
cutout_length = (1.5- 1.28276)/2
result = cq.Workplane('XY').rect(1.5, 0.413793).extrude(0.031034)
result = result.faces('XY').fillet(0.025)
result = result.faces('XY').rect(cutout_length, cutout_width).vertices().fillet(0.025)
result = result.faces('XY').rect(cutout_length, cutout_width).extrude(-0.031034)
result = result.faces('XY').rect(1.5, cutout_width).translate((cutout_length/2 + (1.5 - cutout_length)/2,0, 0)).rect(cutout_length, cutout_width).extrude(-0.031034)
result.val().exportStl('CTP.stl')