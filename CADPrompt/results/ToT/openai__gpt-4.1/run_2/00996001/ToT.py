import cadquery as cq

# Dimensions
total_width = 1.0  # Arbitrary overall width for the table (outside)
total_height = 0.8  # Overall height of the U shape (leg length + tabletop thickness)
leg_width = 0.416667
horizontal_thickness = 0.083333
extrude_height = 0.475
hole_diameter = 0.1375

# Compute tabletop and leg positions
tabletop_length = total_width - 2 * leg_width
leg_height = total_height - horizontal_thickness

# Start from the origin, draw the U shape (upside-down table), bottom at y=0
table = (
    cq.Workplane("XY")
    .moveTo(-total_width/2, 0)                       # Start at left-bottom
    .lineTo(-total_width/2, leg_height)              # Up left leg
    .lineTo(-total_width/2 + leg_width, leg_height)  # Right to left tabletop start
    .lineTo(-total_width/2 + leg_width, total_height) # Up to tabletop top
    .lineTo(total_width/2 - leg_width, total_height) # Across tabletop top
    .lineTo(total_width/2 - leg_width, leg_height)   # Down to right tabletop end
    .lineTo(total_width/2, leg_height)               # Right to right leg
    .lineTo(total_width/2, 0)                        # Down right leg
    .lineTo(total_width/2 - leg_width, 0)            # In on right foot
    .lineTo(total_width/2 - leg_width, leg_height - horizontal_thickness) # Up inner right leg
    .lineTo(-total_width/2 + leg_width, leg_height - horizontal_thickness) # Across inner tabletop
    .lineTo(-total_width/2 + leg_width, 0)           # Down inner left leg
    .close()
    .extrude(extrude_height)
)

# Add hole on the horizontal surface (centered on table top)
hole_y = leg_height + horizontal_thickness/2  # Center of tabletop thickness
table = table.faces('>Z').workplane(centerOption='CenterOfMass').hole(hole_diameter)

# Export as STL
table.val().exportStl("ToT.stl")