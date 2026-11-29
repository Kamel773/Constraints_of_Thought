import cadquery as cq

# Step 1: Define dimensions
length = 0.25  # X
width = 0.75   # Y
height = 0.02  # base plate thickness
cyl_diameter = 0.07
cyl_radius = cyl_diameter / 2
cyl_height = 0.04

# Step 2-3: Create base rectangle and extrude
base = (
    cq.Workplane("XY")
    .rect(length, width, centered=True)
    .extrude(height)
)

# Step 4-5: Determine positions for two cylinders on one (short) end, side by side, horizontally centered
# Place the cylinders on the 'left' short end (min X)
# The centers are horizontally aligned (along Y), and separated by their diameter (tangent)
# Both centers must be at least cyl_radius from the edge

# X position for the cylinder centers (on one short end, just inside the edge)
cyl_center_x = -length/2 + cyl_radius

# Y positions: center the pair at Y=0, so their centers are at
cyl_center_y1 = -cyl_radius/2  # shift down by half radius
cyl_center_y2 = +cyl_radius/2  # shift up by half radius
# But since diameter == distance between centers, they should be separated by cyl_diameter
cyl_center_y1 = -cyl_diameter/2
cyl_center_y2 = +cyl_diameter/2

# Step 6: On the top face, draw and extrude the two cylinders
result = (
    base.faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .pushPoints([(cyl_center_x, cyl_center_y1), (cyl_center_x, cyl_center_y2)])
    .circle(cyl_radius)
    .extrude(cyl_height)
)

# Export as STL
result.val().exportStl("Const.stl")