import cadquery as cq

length = 0.058594
width = 0.75
height = 0.216797
fillet_radius = height - 0.1875

# Create base rectangle and extrude to make a solid first
base = cq.Workplane('XY').rect(length, width).extrude(height)

# Select edges at max Y (top edge) and apply fillet
result = base.edges('>Y').fillet(fillet_radius)

result.val().exportStl('CoV.stl')