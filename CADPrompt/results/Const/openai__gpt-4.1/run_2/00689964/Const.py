import cadquery as cq

# Parameters
hex_side = 0.61859                 # Side length of hex head
hex_height = 0.214286              # Height of hex head
shaft_diameter = 0.321427          # Diameter of shaft
shaft_height = 0.75025             # Height of shaft

# Step 1: Sketch hexagon at origin (XY plane)
# CadQuery's polygon expects circumscribed polygon; need to compute radius from side length
# For a regular hexagon, radius = side / (2*sin(pi/6)) = side / 1
import math
hex_radius = hex_side / (2 * math.sin(math.pi / 6))  # sin(pi/6)=0.5
hex_radius = hex_side / 1.0  # Actually, for hexagon, radius == side

# CadQuery's polygon uses circumscribed radius, which equals side for hexagon.
result = (
    cq.Workplane("XY")
    .polygon(6, hex_side)
    .extrude(hex_height)
)

# Step 2: Get top face of hex head for next sketch
hex_top_face = result.faces("+Z").workplane(centerOption="CenterOfMass")

# Step 3: Draw circle (shaft profile) on top face
shaft_profile = hex_top_face.circle(shaft_diameter / 2)

# Step 4: Extrude shaft upward
shaft = shaft_profile.extrude(shaft_height)

# Step 5: The shaft is perfectly aligned and fused with the hex head
# (Already achieved by the above steps)
screw = result.union(shaft)

# Export STL
screw.val().exportStl("Const.stl")