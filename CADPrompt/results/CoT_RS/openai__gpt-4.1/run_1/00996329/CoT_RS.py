import cadquery as cq

# Dimensions
width = 0.333333          # Bracket width (thickness in x direction)
height = 0.083333         # Bracket height (vertical leg of the 'L')
length = 0.666667         # Bracket length (horizontal leg of the 'L', 0.75 - height)
leg_thickness = height    # Thickness of both legs of the 'L'

# Start a 2D sketch for the 'L' shape on the XY plane
dwg = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .lineTo(0, height + length)                      # Vertical up (total length)
    .lineTo(leg_thickness, height + length)          # Right (width of vertical leg)
    .lineTo(leg_thickness, leg_thickness)            # Down to inner corner
    .lineTo(length + leg_thickness, leg_thickness)   # Right (horizontal leg plus thickness)
    .lineTo(length + leg_thickness, 0)               # Down to bottom
    .close()
)

# Extrude the 2D 'L' sketch to the bracket width (thickness)
bracket = dwg.extrude(width)

# Export as STL
bracket.val().exportStl("CoT_RS.stl")
