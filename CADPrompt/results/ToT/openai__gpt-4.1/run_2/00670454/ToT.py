import cadquery as cq

# Parameters
dx = 1.125         # Length
width = 1.5        # Width
height = 0.039474  # Extrude height
hole_dia = 0.059211
inset_x = 0.108553 # Inset from left edge (x)
inset_y = 0.098684 # Inset from top/bottom (y)

# Create base rectangle
result = (
    cq.Workplane("XY")
    .rect(dx, width)
    .extrude(height)
)

# Calculate hole positions (from center)
x_hole = -dx/2 + inset_x
y_top =  width/2 - inset_y
y_bottom = -width/2 + inset_y

# Drill top and bottom holes
result = (
    result
    .faces('>Z')
    .workplane()
    .pushPoints([(x_hole, y_top), (x_hole, y_bottom)])
    .hole(hole_dia)
)

# Export to STL
result.val().exportStl("ToT.stl")