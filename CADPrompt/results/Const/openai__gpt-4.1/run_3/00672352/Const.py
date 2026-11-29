import cadquery as cq

# Parameters
length = 0.75
width = 0.375
height = 0.015611
hole_diameter = 0.09375
hole_radius = hole_diameter / 2
padding = 0.015625

# Calculate hole center coordinates (top right corner, offset by padding and hole radius)
hole_center_x = length - padding - hole_radius
hole_center_y = width - padding - hole_radius

# Step 1 & 2: Create a rectangular plate
plate = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Step 3, 4 & 5: Add a through hole at the calculated position
result = (
    plate.faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .moveTo(hole_center_x - length/2, hole_center_y - width/2)
    .hole(hole_diameter)
)

# Export to STL
result.val().exportStl("Const.stl")