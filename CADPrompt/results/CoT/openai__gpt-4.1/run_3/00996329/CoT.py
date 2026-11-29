import cadquery as cq

# Parameters
width = 0.333333           # Width of bracket (along X)
height = 0.083333          # Height/thickness of bracket (along Y)
length = 0.666667          # Length of bracket (along Z)
leg_thickness = height     # Thickness of each leg (matching height)

# Create the 2D L shape sketch on the XY plane
sketch = (
    cq.Workplane('XY')
    .moveTo(0, 0)                          # Start at corner
    .lineTo(length, 0)                     # Bottom horizontal leg, right
    .lineTo(length, leg_thickness)         # Up
    .lineTo(leg_thickness, leg_thickness)  # Left
    .lineTo(leg_thickness, width)          # Up
    .lineTo(0, width)                      # Left
    .close()                              # Back to start
)

# Extrude the L shape to the bracket thickness (height)
bracket = sketch.extrude(height)

# Export to STL
bracket.val().exportStl("CoT.stl")