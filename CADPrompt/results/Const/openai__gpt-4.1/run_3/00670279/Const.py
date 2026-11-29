import cadquery as cq

# Step 1: Define outer cylinder parameters
outer_diameter = 1.5
ring_height = 0.26068
outer_radius = outer_diameter / 2.0

# Step 2: Compute inner diameter (hole)
hole_reduction_per_side = 0.013033
hole_diameter = outer_diameter - 2 * hole_reduction_per_side
hole_radius = hole_diameter / 2.0

# Step 3: Create the outer and inner cylinders, both centered at (0, 0, 0)
outer_cyl = cq.Workplane("XY").circle(outer_radius).extrude(ring_height)
inner_cyl = cq.Workplane("XY").circle(hole_radius).extrude(ring_height)

# Step 4: Subtract the inner cylinder from the outer to form the ring
ring = outer_cyl.cut(inner_cyl)

# Step 5: Rotate the ring so it is extruded along the y-axis (make height along Y)
# In CadQuery, extruding along Y can be achieved by rotating around X by 90 deg
ring_y = ring.rotate((0,0,0), (1,0,0), 90)

# Export the result
ring_y.val().exportStl("Const.stl")