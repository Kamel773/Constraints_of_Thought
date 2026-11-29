import cadquery as cq

# Parameters
length = 0.75
width = 0.375
extrude_height = 0.015611
hole_diameter = 0.09375
padding = 0.015625

# Calculate hole center position (top right corner, padding from edges)
hole_center_x = length - padding - (hole_diameter / 2)
hole_center_y = width - padding - (hole_diameter / 2)

# Step 1: Create rectangular base
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(extrude_height)
)

# Step 2 & 3 & 4: Add the circular hole in the top right corner (through all)
result = (
    result.faces(">Z")
    .workplane()
    .center(hole_center_x - (length/2), hole_center_y - (width/2))
    .hole(hole_diameter)
)

# Export to STL
result.val().exportStl("Const.stl")