import cadquery as cq

# Parameters
total_length = 0.75        # X direction
width = 0.375              # Y direction
height = 0.015611          # Z direction
hole_diameter = 0.09375
padding = 0.015625

# Step 1: Create the base rectangle and extrude
result = (
    cq.Workplane("XY")
    .rect(total_length, width)
    .extrude(height)
)

# Step 2: Calculate the position for the hole (top right corner, padding from edges)
hole_x = (total_length / 2) - padding
hole_y = (width / 2) - padding

# Step 3: Add the hole
result = (
    result.faces('>Z')
    .workplane(centerOption="CenterOfMass")
    .transformed(offset=(hole_x, hole_y, 0))
    .hole(hole_diameter)
)

# Step 4: Export to STL
result.val().exportStl("CoT_RS.stl")
