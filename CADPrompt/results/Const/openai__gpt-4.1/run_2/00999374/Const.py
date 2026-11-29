import cadquery as cq
import math

# Step 1: Define the 2D profile of the excavator body by sketching an irregular rhombus
rhombus_points = [
    (-0.215997, -0.071707),
    (0.055332, -0.127154),
    (0.295271, 0.1827015),
    (0.000398, 0.120829)
]
sketch = cq.Workplane("XY").polyline(rhombus_points).close()

# Step 2: Extrude the sketched rhombus profile to create the main body
body_height = 0.493701
main_body = sketch.extrude(body_height)

# Step 3: Create a rectangular prism to represent the shovel's arm or attachment
prism_width = 0.1323
prism_depth = 0.78659
prism_height = 0.203642
prism = cq.Workplane("XY").box(prism_width, prism_depth, prism_height)

# Step 4: Rotate the rectangular prism by -41.7 degrees around the Z-axis
prism_rotated = prism.rotate((0,0,0), (0,0,1), -41.7)

# Step 5: Translate the rotated prism to the specified position
prism_translated = prism_rotated.translate((0.223543, -0.361526, 0.301748))

# Step 6: Attach the transformed prism to the center of one of the extruded edges of the rhombus
# Let's pick the edge between the first and second points
# Find the midpoint of this edge in 3D (z=0 to z=body_height)
edge_start = rhombus_points[0]
edge_end = rhombus_points[1]
edge_mid = (
    (edge_start[0] + edge_end[0]) / 2,
    (edge_start[1] + edge_end[1]) / 2,
    body_height / 2
)

# To ensure proper attachment, move the prism so that its center aligns with edge_mid
# First, get the center of the prism in its current position
# Since we already translated it, get its center:
prism_center = (
    0.223543,
    -0.361526,
    0.301748
)
# Calculate translation vector to move center to edge_mid
attach_vector = (
    edge_mid[0] - prism_center[0],
    edge_mid[1] - prism_center[1],
    edge_mid[2] - prism_center[2]
)
prism_aligned = prism_translated.translate(attach_vector)

# Step 7: Combine the body and the attached prism
excavator = main_body.union(prism_aligned)

# Export the result as STL
excavator.val().exportStl("Const.stl")