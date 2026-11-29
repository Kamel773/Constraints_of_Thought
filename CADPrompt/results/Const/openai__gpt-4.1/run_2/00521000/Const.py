import cadquery as cq
import math

# Step 1: Define main ring dimensions
outer_diameter = 1.5
height = 0.010714

# Step 2: Calculate inner diameter
inner_diameter = outer_diameter - 0.342858

# Step 3: Create ring by subtracting inner cylinder from outer cylinder
outer_cyl = cq.Workplane("XY").circle(outer_diameter/2).extrude(height)
inner_cyl = cq.Workplane("XY").circle(inner_diameter/2).extrude(height)
ring = outer_cyl.cut(inner_cyl)

# Step 4: Calculate hole placement radius
hole_radius_from_center = (outer_diameter/2) - ((outer_diameter - inner_diameter)/4)

# Step 5: Define hole properties
hole_diameter = 0.105429
hole_height = height
num_holes = 3
angle_between_holes = 360 / num_holes  # 120 degrees

# Step 6: Create and subtract holes
holes = cq.Workplane("XY")
for i in range(num_holes):
    angle_deg = i * angle_between_holes
    angle_rad = math.radians(angle_deg)
    x = hole_radius_from_center * math.cos(angle_rad)
    y = hole_radius_from_center * math.sin(angle_rad)
    holes = holes.union(
        cq.Workplane("XY").center(x, y).circle(hole_diameter/2).extrude(hole_height)
    )
ring_with_holes = ring.cut(holes)

# Step 7: Rotate final object by -90 degrees around Z
final_obj = ring_with_holes.rotate((0,0,0), (0,0,1), -90)

# Export
final_obj.val().exportStl("Const.stl")