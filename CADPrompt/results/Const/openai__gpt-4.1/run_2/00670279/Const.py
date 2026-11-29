import cadquery as cq

# Step 1: Define parameters
outer_diameter = 1.5
ring_height = 0.26068
ring_thickness = 0.013033 * 2
hole_diameter = outer_diameter - ring_thickness

# Step 2: Create the outer cylinder (outer boundary of the ring)
ring = cq.Workplane("XY").circle(outer_diameter / 2).extrude(ring_height)

# Step 3: Subtract the central hole (inner cylinder)
ring = ring.faces("<Z").workplane().circle(hole_diameter / 2).cutBlind(ring_height)

# Step 4: Extrude the ring along the y-axis
# In CadQuery, to extrude along the y-axis, we can rotate the ring so its height is along y
y_axis_ring = ring.rotate((0, 0, 0), (0, 0, 1), 90)

# Export the final solid
result = y_axis_ring
result.val().exportStl("Const.stl")