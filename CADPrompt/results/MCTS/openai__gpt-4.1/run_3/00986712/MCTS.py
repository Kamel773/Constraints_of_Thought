import cadquery as cq

# Parameters
length = 0.875     # X direction (long edge)
width = 0.15       # Y direction (short edge)
height = 1.5       # Extrusion depth
fillet_radius = 0.25
hole_diameter = 0.3
hole_radius = hole_diameter / 2
# Use a POSITIVE hole_pad value, or more appropriate value for your geometry
hole_pad = 0.0639  # Padding to add to length and height for hole placement

# Create base rectangle and extrude to height
solid = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Fillet the two vertical (Z) edges at min Y (i.e., at y = -width/2 and x = +-length/2)
# In CadQuery, 'vertical' edges after extruding rectangle are those parallel to Z.
# Let's select all edges at min Y that are vertical. So we use '<Y and |Z'.
solid = solid.edges("<Y and |Z").fillet(fillet_radius)

# Determine hole positions (relative to the origin on the -Y face)
hole_positions = [
    (-length/2 + hole_pad, height/2),  # hole near lower-left corner
    (length/2 - hole_pad, height/2)    # hole near lower-right corner
]

# Drill holes at calculated positions (through the part)
for x, z in hole_positions:
    solid = (
        solid.faces("<Y")
        .workplane(centerOption="CenterOfMass")
        .moveTo(x, z - height/2)  # moveTo uses coordinates relative to face center
        .hole(hole_diameter, width)
    )

# Export as STL
solid.val().exportStl("MCTS.stl")