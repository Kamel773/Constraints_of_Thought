import cadquery as cq

# Parameters
dx = 0.875   # rectangle length (X direction)
dy = 0.15    # rectangle width (Y direction)
height = 1.5 # extrusion height
fillet_r = 0.25
hole_dia = 0.3
hole_pad = -0.639071 # padding to adjust hole position

# Identify corners (lower left, upper left, upper right, lower right)
corners = [(-dx/2, -dy/2),  # lower left
           (-dx/2,  dy/2),  # upper left
           ( dx/2,  dy/2),  # upper right
           ( dx/2, -dy/2)]  # lower right

# Create the rectangle as a solid, then fillet the vertical edges on the left
# The issue before was applying fillet to a 2D wire before extrusion, which does not create a solid
solid = (cq.Workplane("XY")
    .rect(dx, dy)
    .extrude(height)
    .edges("|X and <X").fillet(fillet_r)  # fillet both leftmost vertical edges
)

# Hole positions (relative to center of face)
hole_x = -dx/2 + hole_pad  # shift from left edge inward by hole_pad
hole_y = 0
hole_z1 = -height/2 + hole_pad  # near bottom (lower left)
hole_z2 =  height/2 - hole_pad  # near top (upper left)

# Place holes on the left face (minimum X face)
result = (solid
    .faces("<X").workplane(centerOption="CenterOfMass")
    .pushPoints([(hole_y, hole_z1), (hole_y, hole_z2)])
    .hole(hole_dia, depth=dx)
)

# Export STL
result.val().exportStl("CoT_RS.stl")
