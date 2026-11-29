from cadquery import cq

# Define the parameters of the hexagonal prism
num_sides = 6
side_length = 1.5
extrusion_height = 0.016238

# Create a 2D hexagon shape with the given side length
hexagon = cq.Workplane("XY").polygon(num_sides, side_length)

# Extrude the 2D hexagon shape to create the 3D prism
prism = hexagon.extrude(extrusion_height)

# Verify the resulting 3D object matches the given dimensions
assert round(prism.val().BoundingBox().xmax - prism.val().BoundingBox().xmin, 6) == round(side_length, 6)
assert round(prism.val().BoundingBox().zmax - prism.val().BoundingBox().zmin, 6) == round(extrusion_height, 6)
assert len(prism.val().Faces()) == num_sides + 2

# Save the resulting 3D object as an STL file
prism.val().exportStl("Const.stl")