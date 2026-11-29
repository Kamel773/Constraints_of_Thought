import cadquery as cq

# Step 1: Define the right triangle profile in the ZX plane
base = 0.75
height = 0.75
thickness = 0.03

# Coordinates in ZX plane (y=0)
p1 = (0, 0, 0)  # right angle at origin
p2 = (base, 0, 0)
p3 = (0, 0, height)

# Create the triangle profile on the ZX plane
triangle_wire = cq.Workplane("ZX").polyline([p1, p2, p3, p1]).close()

# Step 3: Extrude the triangle along the Y axis to create the prism
prism = triangle_wire.extrude(thickness, both=False)

# Step 4: Center the prism along the Y-axis
y_center = prism.val().BoundingBox().center.y
prism = prism.translate((0, -y_center, 0))

# Export the solid as STL
prism.val().exportStl("Const.stl")