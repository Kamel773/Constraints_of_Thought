import cadquery as cq

# Step 1: Define parameters
length = 0.668421
width = 0.334211
height = 0.668421
circle_diameter = 0.2625
circle_radius = circle_diameter / 2

# Step 2: Create base rectangle and immediately extrude
base = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Step 3: Create circle for cutout at top-right corner, also extruded
# Since the base is extruded from Z=0 to Z=height, the cutout needs to be extruded through the height
circle_center_x = length / 2
circle_center_y = width / 2
cutout = (
    cq.Workplane("XY")
    .center(circle_center_x, circle_center_y)
    .circle(circle_radius)
    .extrude(height)
)

# Step 4: Subtract the cutout from the base (corner cutout)
solid = base.cut(cutout)

# Export the result
solid.val().exportStl("Const.stl")