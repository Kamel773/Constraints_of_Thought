import cadquery as cq

# Step 1: Define base and height
base = 0.20312
height = 0.20312
extrude_height = 0.75

# Create the right triangle in the XY plane, right angle at (0,0)
triangle_pts = [
    (0, 0),                  # right angle vertex
    (base, 0),               # along X (base)
    (0, height)              # along Y (height)
]
triangle_wire = cq.Workplane("XY").polyline(triangle_pts).close()

# Step 2: Extrude along Z axis
tri_prism = triangle_wire.extrude(extrude_height)

# Step 3: Rotate -90 deg around Y axis
tri_prism_rot = tri_prism.rotate((0,0,0), (0,1,0), -90)

# Export
tri_prism_rot.val().exportStl("Const.stl")