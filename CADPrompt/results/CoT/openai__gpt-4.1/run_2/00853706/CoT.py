import cadquery as cq
import math

# Step 1: Create base hexagon
side1 = 1.15342
height1 = 0.249723
# Calculate radius from side length for hexagon: r = s / (2 * sin(pi/6))
r1 = side1 / (2 * math.sin(math.pi/6))  # sin(30 deg) = 0.5, so r1 = side1
r1 = side1  # For regular hexagon, circumradius = side length
hex1 = cq.Workplane('XY').polygon(6, 2 * r1 * math.sin(math.pi/6)).extrude(height1)

# Step 2: Second hexagon on top, slightly rotated
side2 = 0.865066
height2 = 0.199778
r2 = side2  # Same as above
rotation2 = 360/12  # 30 degrees rotation
hex2 = (
    cq.Workplane('XY')
      .workplane(offset=height1)
      .transformed(rotate=(0, 0, rotation2))
      .polygon(6, 2 * r2 * math.sin(math.pi/6))
      .extrude(height2)
)

# Step 3: Third hexagon on top, slightly differently rotated
side3 = 0.576711
height3 = 0.099889
r3 = side3
rotation3 = 360/18  # 20 degrees rotation
hex3 = (
    cq.Workplane('XY')
      .workplane(offset=height1 + height2)
      .transformed(rotate=(0, 0, rotation3))
      .polygon(6, 2 * r3 * math.sin(math.pi/6))
      .extrude(height3)
)

# Step 4: Triangle on top, slightly differently rotated
# Given: effective radius = 0.228054 from side length formula
# For equilateral triangle, circumradius R = s / (sqrt(3))
r_tri = 0.228054
height4 = 0.079911
rotation4 = 13  # arbitrary, not multiple of 60 or 120
triangle = (
    cq.Workplane('XY')
      .workplane(offset=height1 + height2 + height3)
      .transformed(rotate=(0, 0, rotation4))
      .polygon(3, 2 * r_tri * math.sin(math.pi/3))
      .extrude(height4)
)

# Combine all solids
result = hex1.union(hex2).union(hex3).union(triangle)

# Export as STL
result.val().exportStl("CoT.stl")
