import cadquery as cq

# Parameters
length = 0.875  # X direction
width = 0.15    # Y direction
height = 1.5    # Z direction
fillet_radius = 0.25
hole_diameter = 0.3
hole_radius = hole_diameter / 2
hole_offset = -0.639071  # padding to be applied to positions for holes

# 1. Create the rectangle and fillet two corners on the same long edge
workplane = cq.Workplane("XY")

# Draw rectangle centered at origin and immediately extrude to get a solid
solid = (
    workplane
    .rect(length, width)
    .extrude(height)
)

# Fillet the two bottom corners (y = -width/2) on the long edge
# To fillet only those two vertical edges, select them precisely
edges_to_fillet = solid.edges(
    lambda e: (
        cq.selectors.TypeSelector('Edge').test(e)
        and abs(e.startPoint().y + width/2) < 1e-6
        and abs(e.startPoint().z) < 1e-6 and abs(e.endPoint().z - height) < 1e-6
    ) or (
        abs(e.endPoint().y + width/2) < 1e-6
        and abs(e.endPoint().z) < 1e-6 and abs(e.startPoint().z - height) < 1e-6
    )
)
solid = edges_to_fillet.fillet(fillet_radius)

# 2. Create two holes on the same (bottom) long edge, near the two filleted corners
#    Each hole is positioned near (-length/2, -width/2) and (+length/2, -width/2),
#    but with 'hole_offset' added to both X (length) positions per instructions.

# Calculate X positions for left and right corners
x_left = -length/2 + hole_offset
x_right = length/2 + hole_offset
# Y: at the bottom edge
y_hole = -width/2

hole_centers = [
    (x_left, y_hole),
    (x_right, y_hole)
]

# Drill the holes through the body from the top face (Z+)
solid = (
    solid
    .faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .pushPoints(hole_centers)
    .hole(hole_diameter, height)
)

# Export to STL
solid.val().exportStl("MCTS.stl")