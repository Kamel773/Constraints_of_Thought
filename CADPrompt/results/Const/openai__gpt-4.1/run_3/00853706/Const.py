import cadquery as cq
import math

# Step 1: Base hexagon
side1 = 1.15342
height1 = 0.249723
# Calculate the radius of the circumscribed circle for the hexagon
deg_to_rad = math.pi / 180.0
radius1 = side1 / (2 * math.sin(math.pi/6))  # pi/6 = 30deg for n=6
base = cq.Workplane("XY").polygon(6, 2*radius1).extrude(height1)

# Step 2: Second, smaller hexagon, rotated 10 deg
side2 = 0.865066
height2 = 0.199778
radius2 = side2 / (2 * math.sin(math.pi/6))
second_hex = (
    base.faces("<Z")
    .workplane(centerOption='CenterOfMass')
    .transformed(rotate=(0, 0, 10))
    .polygon(6, 2*radius2)
    .extrude(height2)
)

# Step 3: Third, even smaller hexagon, rotated 25 deg
side3 = 0.576711
height3 = 0.099889
radius3 = side3 / (2 * math.sin(math.pi/6))
third_hex = (
    second_hex.faces("<Z")
    .workplane(centerOption='CenterOfMass')
    .transformed(rotate=(0, 0, 25))
    .polygon(6, 2*radius3)
    .extrude(height3)
)

# Step 4: Triangle on top, circumscribed radius given, rotated 18 deg
eff_radius_tri = 0.228054
height4 = 0.079911
triangle = (
    third_hex.faces("<Z")
    .workplane(centerOption='CenterOfMass')
    .transformed(rotate=(0, 0, 18))
    .polygon(3, 2*eff_radius_tri)
    .extrude(height4)
)

# Export the final object
triangle.val().exportStl("Const.stl")