from cadquery import cq

# Step 1: Create a rectangular base with specified dimensions.
length = 1.49973
width = 0.16071
rect = cq.Workplane("XY").rect(length, width)

# Step 2: Add semi-circular ends to the rectangle.
radius = width / 2
semi_circle1 = cq.Workplane("XY").moveTo(length / 2 - radius, width / 2).circle(radius).extrude(-width / 2)
semi_circle2 = cq.Workplane("XY").moveTo(-length / 2 + radius, width / 2).circle(radius).extrude(-width / 2)

# Step 3: Extrude the shape to create a 3D object with specified thickness.
thickness = 0.05357
extruded_shape = rect.extrude(thickness)

# Step 4: Create a hole with specified diameter near the center of one semi-circular end.
hole_diameter = 0.080357
distance_to_center = radius - hole_diameter / 2
hole1 = cq.Workplane("XY").moveTo(length / 2 - distance_to_center, 0).circle(hole_diameter / 2).extrude(-thickness)

# Step 5: Create another hole with the same specifications near the center of the other semi-circular end.
hole2 = cq.Workplane("XY").moveTo(-length / 2 + distance_to_center, 0).circle(hole_diameter / 2).extrude(-thickness)

# Combine all shapes
result = extruded_shape - hole1 - hole2

# Save the result as an STL file
result.val().exportStl("Const.stl")