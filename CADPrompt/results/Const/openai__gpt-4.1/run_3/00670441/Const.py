import cadquery as cq
import math

# Step 1: Construct a regular octagon in the XY plane with each side measuring 1.00328 units.
num_sides = 8
side_length = 1.00328
radius = side_length / (2 * math.sin(math.pi / num_sides))

# Create the octagon in the XY plane centered at the origin
octagon = (
    cq.Workplane("XY")
    .polygon(num_sides, 2 * radius)
)

# Step 2: Extrude the octagonal face to create a 3D solid of the specified height.
height = 0.271665
solid = octagon.extrude(height)

# Step 3: Rotate the extruded octagonal prism 22.4 degrees about the Z-axis.
solid = solid.rotate((0, 0, 0), (0, 0, 1), 22.4)

# Step 4: Rotate -90 degrees around the X-axis.
solid = solid.rotate((0, 0, 0), (1, 0, 0), -90)

# Step 5: Translate to the specified position.
solid = solid.translate((-0.176576, 0, 0.286546))

# Export the solid as STL
solid.val().exportStl("Const.stl")