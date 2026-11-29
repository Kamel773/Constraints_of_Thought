import cadquery as cq

length = 0.058594
width = 0.75
height = 0.216797
# Fillet radius should not be larger than what the geometry allows
# Original: fillet_radius = height - 0.1875  # This is negative (0.216797-0.1875 = 0.029297), but let's check
fillet_radius = 0.025  # A safe, small positive value 

# Create a rectangle on the XY plane and extrude it to get a solid
wp = cq.Workplane('XY')
solid = wp.rect(length, width).extrude(height)
# Fillet only the vertical edges
result = solid.edges('|Z').fillet(fillet_radius)

# Export to STL
result.val().exportStl('CoV.stl')