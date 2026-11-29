import cadquery as cq
import math

# Step 1: Base hexagon
side1 = 1.15342
height1 = 0.249723
radius1 = side1 / (2 * math.sin(math.pi / 6))  # Hexagon circumradius
doc = cq.Workplane("XY").polygon(6, 2 * radius1).extrude(height1)

# Step 2: Second hexagon, smaller, rotated slightly
side2 = 0.865066
height2 = 0.199778
radius2 = side2 / (2 * math.sin(math.pi / 6))
rotation2 = 15  # degrees, to avoid vertex alignment
doc = doc.faces("<Z").workplane().transformed(rotate=(0, 0, rotation2)).polygon(6, 2 * radius2).extrude(height2)

# Step 3: Third hexagon, even smaller, rotated differently
side3 = 0.576711
height3 = 0.099889
radius3 = side3 / (2 * math.sin(math.pi / 6))
rotation3 = 30  # degrees, further rotation
doc = doc.faces("<Z").workplane().transformed(rotate=(0, 0, rotation3)).polygon(6, 2 * radius3).extrude(height3)

# Step 4: Triangle, on top, rotated
# Given: effective radius (from side length formula); for triangle, circumradius = s / (2*sin(pi/3))
triangle_side = 0.228054 * 2 * math.sin(math.pi/3)  # Reverse formula to get side length from given radius
height4 = 0.079911
rotation4 = 22  # degrees, to avoid vertex alignment
triangle_radius = 0.228054

doc = doc.faces("<Z").workplane().transformed(rotate=(0, 0, rotation4)).polygon(3, 2 * triangle_radius).extrude(height4)

# Export
cq.exporters.export(doc.val(), "CoT.stl")