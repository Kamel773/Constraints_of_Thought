import cadquery as cq
import math

# Step 1: Construct a regular octagon in the XY plane so that each side is exactly 1.00328 units.
# The radius R of a regular polygon with n sides and side length s is:
#   R = s / (2 * sin(pi / n))
num_sides = 8
side_length = 1.00328
radius = side_length / (2 * math.sin(math.pi / num_sides))

# Create the octagon polygon in the XY plane
octagon = (
    cq.Workplane("XY")
    .polygon(num_sides, 2 * radius)
)

# Step 2: Extrude the octagon sketch along the Z-axis to height 0.271665 units
height = 0.271665
solid = octagon.extrude(height)

# Step 3: Rotate the extruded octagonal solid by 22.4 degrees about the Z-axis
solid = solid.rotate((0, 0, 0), (0, 0, 1), 22.4)

# Step 4: Rotate the object by -90 degrees about the X-axis
solid = solid.rotate((0, 0, 0), (1, 0, 0), -90)

# Step 5: Translate the object to the final position
solid = solid.translate((-0.176576, 0, 0.286546))

# Export the solid to STL file
solid.val().exportStl("Const.stl")