import cadquery as cq
import math

# Step 1: Create base hexagon
side1 = 1.15342
hex1_radius = side1 / (2 * math.sin(math.pi/6))  # side = r * sin(pi/n) / sin(pi - pi/n)
hex1 = cq.Workplane("XY").polygon(6, 2*hex1_radius*math.sin(math.pi/6)).rotate((0,0,0), (0,0,1), 0).extrude(0.249723)

# Step 2: Create second hexagon atop the first, rotated
side2 = 0.865066
hex2_radius = side2 / (2 * math.sin(math.pi/6))
hex2 = (
    cq.Workplane("XY")
    .polygon(6, 2*hex2_radius*math.sin(math.pi/6))
    .rotate((0,0,0), (0,0,1), 15)
    .translate((0,0,0.249723))
    .extrude(0.199778)
)

# Step 3: Third smaller hexagon atop the second, rotated differently
side3 = 0.576711
hex3_radius = side3 / (2 * math.sin(math.pi/6))
hex3 = (
    cq.Workplane("XY")
    .polygon(6, 2*hex3_radius*math.sin(math.pi/6))
    .rotate((0,0,0), (0,0,1), 32)
    .translate((0,0,0.249723+0.199778))
    .extrude(0.099889)
)

# Step 4: Triangle on top, determine effective radius from side length
tri_side = 0.228054 / math.sin(math.pi/3)  # effective radius = side / (2*sin(pi/n)), n=3
tri_radius = tri_side / (2*math.sin(math.pi/3))
tri = (
    cq.Workplane("XY")
    .polygon(3, 2*tri_radius*math.sin(math.pi/3))
    .rotate((0,0,0), (0,0,1), 21)
    .translate((0,0,0.249723+0.199778+0.099889))
    .extrude(0.079911)
)

# Combine all parts
result = hex1.union(hex2).union(hex3).union(tri)

result.val().exportStl("CoT_RS.stl")