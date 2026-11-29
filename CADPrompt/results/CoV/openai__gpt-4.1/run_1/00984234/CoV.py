import cadquery as cq

# Create the main rectangle as a 2D sketch
main = cq.Workplane('XY').rect(0.982759, 0.124138)

# Create two cutout rectangles as 2D sketches, positioned appropriately
cutout1 = cq.Workplane('XY').rect(0.444828, 0.124138).translate((-0.2699655, 0, 0))
cutout2 = cq.Workplane('XY').rect(0.444828, 0.124138).translate((0.2699655, 0, 0))

# To perform cut operations, we need a 3D solid. So, first extrude the main sketch
main_solid = main.extrude(0.827586)

# Extrude the cutouts as well for 3D cut
cutout1_solid = cutout1.extrude(0.827586)
cutout2_solid = cutout2.extrude(0.827586)

# Cut out both cutout solids from the main solid
result = main_solid.cut(cutout1_solid).cut(cutout2_solid)

# Move the solid to the desired position
result = result.translate((0, -0.124138/2, 0.077586))

# Export the solid to STL
result.val().exportStl('CoV.stl')