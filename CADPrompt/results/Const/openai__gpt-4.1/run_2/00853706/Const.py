import cadquery as cq
import math

# Step 1: Create base hexagon sketch with side length 1.15342
hex1_side = 1.15342
hex1_radius = hex1_side / (2 * math.sin(math.pi / 6))  # R = s / (2*sin(pi/n))
base = cq.Workplane("XY").polygon(6, 2*hex1_radius)

# Step 2: Extrude base hexagon
layer1_height = 0.249723
solid = base.extrude(layer1_height)

# Step 3: Second hexagon on top, side length 0.865066, rotate 10 deg
hex2_side = 0.865066
hex2_radius = hex2_side / (2 * math.sin(math.pi / 6))
layer2_sketch = (
    solid.faces("<Z")
    .workplane(centerOption="CenterOfMass")
    .transformed(rotate=(0, 0, 10))
    .polygon(6, 2*hex2_radius)
)

# Step 4: Extrude second hexagon
layer2_height = 0.199778
solid = layer2_sketch.extrude(layer2_height, combine=True)

# Step 5: Third hexagon on top, side length 0.576711, rotate 20 deg
hex3_side = 0.576711
hex3_radius = hex3_side / (2 * math.sin(math.pi / 6))
layer3_sketch = (
    solid.faces("<Z")
    .workplane(centerOption="CenterOfMass")
    .transformed(rotate=(0, 0, 20))
    .polygon(6, 2*hex3_radius)
)

# Step 6: Extrude third hexagon
layer3_height = 0.099889
solid = layer3_sketch.extrude(layer3_height, combine=True)

# Step 7: Triangle on top, circumscribed radius 0.228054, rotate 35 deg
tri_radius = 0.228054
layer4_sketch = (
    solid.faces("<Z")
    .workplane(centerOption="CenterOfMass")
    .transformed(rotate=(0, 0, 35))
    .polygon(3, 2*tri_radius)
)

# Step 8: Extrude triangle
layer4_height = 0.079911
solid = layer4_sketch.extrude(layer4_height, combine=True)

# Export
solid.val().exportStl("Const.stl")