from cadquery import cq

# Create a new CadQuery part
result = (cq.Workplane('XY').moveTo(0.260308/2, 0).circle(0.489821) 
          .moveTo(-0.260308/2, 0).circle(0.489821))

# Create two smaller overlapping circles for cutouts
cutout = (cq.Workplane('XY').moveTo(0.260308/2, 0).circle(0.319623) 
                       .moveTo(-0.260308/2, 0).circle(0.319623))

# Extrude the resulting 2D shapes to a height of 0.006808 units
result = result.extrude(0.006808)
cutout = cutout.extrude(0.006808)

# Cut out the smaller circles from the larger shape
result = result.cut(cutout)

# Save the output as an STL file
result.val().exportStl("CoT.stl")