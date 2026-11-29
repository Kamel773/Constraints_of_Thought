import cadquery as cq

# Parameters
length = 0.668421
width = 0.334211
extrude_height = 0.668421
circle_diameter = 0.2625
circle_radius = circle_diameter / 2

# Step 1: Create square base at origin (bottom-left at (0,0)), then extrude
base = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(extrude_height)
)

# Step 2: Draw circle at top-right corner (center at (length/2, width/2)), then extrude
circle = (
    cq.Workplane("XY")
    .center(length/2, width/2)
    .center(length/2, width/2)  # The rect is centered on (0,0), so top-right is (length/2, width/2)
    .circle(circle_radius)
    .extrude(extrude_height)
)

# Step 3: Subtract the circle from the base
solid = base.cut(circle)

# Export as STL
solid.val().exportStl("Const.stl")