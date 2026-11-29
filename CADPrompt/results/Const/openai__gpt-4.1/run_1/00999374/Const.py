import cadquery as cq
import math

# Step 1: Define the key points of the irregular rhombus
rhombus_points = [
    (-0.215997, -0.071707),
    (0.055332, -0.127154),
    (0.296271, 0.1827),
    (0.000731, 0.120829)
]

# Step 2: Create a closed wire (polygon) connecting the four rhombus points
sketch = cq.Workplane("XY").polyline(rhombus_points).close()

# Step 3: Extrude the 2D rhombus sketch along the Z axis to form the main body
extrude_height = 0.493701
main_body = sketch.extrude(extrude_height)

# Step 4: Create a rectangular prism representing the shovel arm
prism_length = 0.1323
prism_width = 0.78659
prism_height = 0.203642
prism = cq.Workplane("XY").box(prism_length, prism_width, prism_height, centered=(True, True, True))

# Step 5: Rotate the rectangular prism by -41.7 degrees around the Z axis
prism_rotated = prism.rotate((0, 0, 0), (0, 0, 1), -41.7)

# Step 6: Translate the rotated prism to its target position
prism_position = (0.223543, -0.361526, 0.301748)
prism_transformed = prism_rotated.translate(prism_position)

# Step 7: Attach the rectangular prism to the extruded rhombus body
result = main_body.union(prism_transformed)

# Export as STL
result.val().exportStl("Const.stl")