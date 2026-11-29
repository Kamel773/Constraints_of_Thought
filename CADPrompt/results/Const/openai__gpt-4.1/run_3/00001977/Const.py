import cadquery as cq

# Step 1: Define the 2D right triangle profile
# Right angle at (0, 0), base along X, height along Y
base = 0.20312
height = 0.20312
triangle_pts = [
    (0, 0),            # Right angle vertex
    (base, 0),         # Base endpoint
    (0, height),       # Height endpoint
]
triangle_wire = cq.Workplane("XY").polyline(triangle_pts).close()

# Step 2: Extrude the 2D triangle profile to 3D solid
extrude_height = 0.75
solid = triangle_wire.extrude(extrude_height)

# Step 3: Rotate the solid by -90 deg around the Y axis
rotated_solid = solid.rotate((0,0,0), (0,1,0), -90)

# Export
rotated_solid.val().exportStl("Const.stl")