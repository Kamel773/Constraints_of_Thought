import cadquery as cq

# Parameters
length = 0.875
width = 0.15
height = 1.5
fillet_radius = 0.25
hole_diameter = 0.3
hole_offset = -0.639071

# Step 1: Create the base rectangle and extrude
base = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Step 2: Fillet two corners on the same long edge (lower left and lower right)
# Corrected edge selector syntax for cadquery
solid = (
    base
    .edges((cq.selectors.BoxSelector((-length/2, -width/2, 0), (length/2, width/2, 0.0001))) & cq.selectors.NearestToPointSelector((-(length/2), -(width/2), 0)))
    .fillet(fillet_radius)
)
# However, to select the two bottom long edges, let's use string selector for bottom face and X edges:
solid = (
    base
    .edges("|Z and <Y")
    .fillet(fillet_radius)
)

# Step 3: Locate positions for the two holes near the filleted corners (bottom left and bottom right)
hole_positions = [
    (-(length/2) + hole_offset, -width/2 + hole_offset),
    ((length/2) + hole_offset, -width/2 + hole_offset)
]

# Step 4: Create two holes from the bottom face through the part
wp = solid.faces("<Z").workplane(centerOption="CenterOfMass").pushPoints(hole_positions).hole(hole_diameter)

result = wp

# Export as STL
result.val().exportStl("Const.stl")