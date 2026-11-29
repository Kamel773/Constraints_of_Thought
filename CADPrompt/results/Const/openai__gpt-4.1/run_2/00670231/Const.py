import cadquery as cq

# Parameters
length = 0.9     # Rectangle length (X direction)
width = 1.5      # Rectangle width (Y direction)
height = 0.75    # Extrusion height (Z direction)
hole_diameter = 0.45
hole_offset = 0.075  # Offset from center along length (X)

# Step 1: Create the rectangle base profile
rect = (
    cq.Workplane("XY")
    .rect(length, width)
)

# Step 2: Extrude the rectangle to specified height
solid = rect.extrude(height)

# Step 3: Calculate the hole center (offset along X from center)
hole_center_x = (length / 2) - hole_offset
hole_center_y = 0

# Step 4: Add the circular hole through the block
result = (
    solid.faces("+Z")
    .workplane(centerOption="CenterOfMass")  # Correct value is 'CenterOfMass'
    .center(hole_center_x, hole_center_y)
    .hole(hole_diameter)
)

# Export the result as STL
result.val().exportStl("Const.stl")