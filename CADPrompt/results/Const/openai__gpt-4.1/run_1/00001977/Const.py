import cadquery as cq

# Step 1: Define triangle base and height
base = 0.20312
height = 0.20312
extrude_height = 0.75

# Define the 2D right triangle profile in the XY plane, right angle at (0, 0)
triangle_points = [
    (0, 0),             # Right angle corner
    (base, 0),         # Base corner
    (0, height),       # Height corner
    (0, 0)             # Close the triangle
]

profile = cq.Workplane("XY").polyline(triangle_points).close()

# Step 2: Extrude the triangle profile along the Z-axis
solid = profile.extrude(extrude_height)

# Step 3: Rotate the resulting solid by -90 degrees about the Y axis
solid = solid.rotate((0, 0, 0), (0, 1, 0), -90)

# Export as STL
solid.val().exportStl("Const.stl")