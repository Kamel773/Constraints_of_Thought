import cadquery as cq

# Rectangle parameters
length = 0.875
width = 0.15
height = 1.5
fillet_radius = 0.25

# Hole parameters
hole_diameter = 0.3
hole_radius = hole_diameter / 2
hole_padding = -0.639071  # Padding to length and height during hole placement

# 1. Create the base rectangle and EXTRUDE to form a solid
solid = cq.Workplane('XY').rect(length, width).extrude(height)

# 2. Select the two EDGES on the left edge (lowest X) for filleting
solid = solid.edges('<X').fillet(fillet_radius)

# 3. Calculate hole positions
hole_x = -length/2 + hole_padding  # Towards the filleted side
# Z is height; holes will go through part from top face.
hole_positions = [
    (hole_x, -width/2 + hole_padding),  # Near bottom-left (filleted)
    (hole_x, width/2 - hole_padding)    # Near top-left (filleted)
]

# 4. Drill the two holes through the part
for x, y in hole_positions:
    # move to x, y on the TOP face and drill a hole through the part
    solid = solid.faces('>Z').workplane(centerOption='CenterOfMass').transformed(offset=(x, y, 0)).hole(hole_diameter, height)

# 5. Export the STL
solid.val().exportStl('CoT_RS.stl')
